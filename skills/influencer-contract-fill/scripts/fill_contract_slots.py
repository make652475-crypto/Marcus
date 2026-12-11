#!/usr/bin/env python3
import argparse
import json
import math
import re
import tempfile
from pathlib import Path
from xml.dom import Node, minidom
from zipfile import ZipFile


WORD_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
XML_NS = "http://www.w3.org/XML/1998/namespace"
DOCUMENT = "word/document.xml"
FIELDS = {
    "agreement_date": "Confirmed agreement date",
    "rate": "Confirmed rate, using a numeric amount if the template supplies currency",
    "platform": "Confirmed platform or platforms",
    "availability_phrase": "Publication timing phrase",
    "availability_target": "Confirmed date or relative deadline",
    "short_link": "Creator-specific URL",
    "brief_date": "Confirmed briefing or delivery date",
    "first_payment_percent": "Numeric first payment percentage",
    "second_payment_percent": "Numeric second payment percentage",
}
MARKER = re.compile(r"(\s*)\{\{([a-z_]+)\}\}(\s*)\Z")
INVALID_XML = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]")


def word_element(element, name):
    return element.nodeType == Node.ELEMENT_NODE and element.namespaceURI == WORD_NS and element.localName == name


def insertion_groups(paragraph):
    current = []
    for child in paragraph.childNodes:
        if word_element(child, "ins"):
            current.extend(child.getElementsByTagNameNS(WORD_NS, "t"))
        elif child.nodeType == Node.ELEMENT_NODE and current:
            yield current
            current = []
    if current:
        yield current


def fill(document, values):
    body = document.getElementsByTagNameNS(WORD_NS, "body")[0]
    filled = set()
    for paragraph in body.childNodes:
        if not word_element(paragraph, "p"):
            continue
        for nodes in insertion_groups(paragraph):
            old = "".join(child.data for node in nodes for child in node.childNodes if child.nodeType == Node.TEXT_NODE)
            if "{{" not in old:
                continue
            match = MARKER.fullmatch(old)
            if not match:
                raise ValueError("Each field marker must occupy its own tracked insertion group.")
            before, field, after = match.groups()
            if field not in FIELDS or field not in values:
                raise ValueError(f"Unknown field or missing confirmed value: {field}")
            first, *others = nodes
            for node in [first, *others]:
                for child in list(node.childNodes):
                    node.removeChild(child)
            first.appendChild(document.createTextNode(f"{before}{values[field]}{after}"))
            first.setAttributeNS(XML_NS, "xml:space", "preserve")
            filled.add(field)
    if not filled:
        raise ValueError("No tracked field markers found in the main document body.")
    if values.keys() - filled:
        raise ValueError(f"Provided values without tracked field markers: {', '.join(sorted(values.keys() - filled))}")
    return filled


def main():
    parser = argparse.ArgumentParser(description="Fill Word fields in existing tracked insertions.")
    parser.add_argument("--template", type=Path)
    parser.add_argument("--values", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--print-schema", action="store_true")
    args = parser.parse_args()
    if args.print_schema:
        print(json.dumps(FIELDS, indent=2))
        return
    if not all((args.template, args.values, args.output)):
        parser.error("--template, --values, and --output are required")
    if args.template.resolve() == args.output.resolve() or args.output.exists():
        parser.error("Choose a new output path to preserve existing files.")

    values = json.loads(args.values.read_text(encoding="utf-8-sig"))
    if not isinstance(values, dict) or any(
        key not in FIELDS
        or type(value) not in (str, float, int)
        or (isinstance(value, float) and not math.isfinite(value))
        or not str(value).strip()
        or INVALID_XML.search(str(value))
        for key, value in values.items()
    ):
        parser.error("Provide a JSON object of known fields with nonempty text or finite numbers.")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(args.template) as template, tempfile.TemporaryDirectory(dir=args.output.parent) as scratch:
        document = minidom.parseString(template.read(DOCUMENT))
        filled = fill(document, values)
        draft = Path(scratch) / "filled.docx"
        with ZipFile(draft, "w") as output:
            for entry in template.infolist():
                data = document.toxml(encoding="UTF-8", standalone=True) if entry.filename == DOCUMENT else template.read(entry)
                output.writestr(entry, data)
        draft.rename(args.output)
    print(f"Wrote {args.output}")
    print(f"Filled tracked fields: {', '.join(sorted(filled))}")


if __name__ == "__main__":
    main()

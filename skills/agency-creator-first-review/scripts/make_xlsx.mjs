// Usage: node make_xlsx.mjs <rows.json> <out.xlsx> [sheetName]
// rows.json = { "header": ["行号", ...], "rows": [["606", ...], ...], "numericCols": [3,4,6] }
// Dependency-free xlsx writer (inline strings, deflate zip). Works on this Windows machine where python is unavailable.
import fs from 'fs';
import zlib from 'zlib';

const [,, inPath, outPath, sheetName = '一审'] = process.argv;
if (!inPath || !outPath) { console.error('usage: node make_xlsx.mjs rows.json out.xlsx [sheetName]'); process.exit(1); }
const { header, rows, numericCols = [] } = JSON.parse(fs.readFileSync(inPath, 'utf8'));
const all = [header, ...rows];
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const col = n => { let s = ''; while (n > 0) { const m = (n - 1) % 26; s = String.fromCharCode(65 + m) + s; n = Math.floor((n - 1) / 26); } return s; };

let sheetRows = '';
all.forEach((r, ri) => {
  let cells = '';
  r.forEach((v, ci) => {
    if (v === '' || v == null) return;
    const ref = col(ci + 1) + (ri + 1);
    if (ri > 0 && numericCols.includes(ci) && !isNaN(Number(v))) cells += `<c r="${ref}"><v>${v}</v></c>`;
    else cells += `<c r="${ref}" t="inlineStr"><is><t xml:space="preserve">${esc(v)}</t></is></c>`;
  });
  sheetRows += `<row r="${ri + 1}">${cells}</row>`;
});

const X = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n';
const parts = [
  ['[Content_Types].xml', X + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/></Types>'],
  ['_rels/.rels', X + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>'],
  ['xl/workbook.xml', X + `<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="${esc(sheetName)}" sheetId="1" r:id="rId1"/></sheets></workbook>`],
  ['xl/_rels/workbook.xml.rels', X + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/></Relationships>'],
  ['xl/worksheets/sheet1.xml', X + `<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>${sheetRows}</sheetData></worksheet>`],
];

const T = (() => { const t = []; for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
const crc32 = b => { let c = 0xFFFFFFFF; for (let i = 0; i < b.length; i++) c = T[(c ^ b[i]) & 0xFF] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; };
const local = [], central = []; let off = 0;
for (const [name, content] of parts) {
  const data = Buffer.from(content, 'utf8'), comp = zlib.deflateRawSync(data), nb = Buffer.from(name, 'utf8'), crc = crc32(data);
  const lh = Buffer.alloc(30); lh.writeUInt32LE(0x04034b50, 0); lh.writeUInt16LE(20, 4); lh.writeUInt16LE(8, 8); lh.writeUInt16LE(0x21, 12);
  lh.writeUInt32LE(crc, 14); lh.writeUInt32LE(comp.length, 18); lh.writeUInt32LE(data.length, 22); lh.writeUInt16LE(nb.length, 26);
  local.push(lh, nb, comp);
  const ch = Buffer.alloc(46); ch.writeUInt32LE(0x02014b50, 0); ch.writeUInt16LE(20, 4); ch.writeUInt16LE(20, 6); ch.writeUInt16LE(8, 10); ch.writeUInt16LE(0x21, 14);
  ch.writeUInt32LE(crc, 16); ch.writeUInt32LE(comp.length, 20); ch.writeUInt32LE(data.length, 24); ch.writeUInt16LE(nb.length, 28); ch.writeUInt32LE(off, 42);
  central.push(ch, nb); off += lh.length + nb.length + comp.length;
}
const cb = Buffer.concat(central), lb = Buffer.concat(local);
const eo = Buffer.alloc(22); eo.writeUInt32LE(0x06054b50, 0); eo.writeUInt16LE(parts.length, 8); eo.writeUInt16LE(parts.length, 10); eo.writeUInt32LE(cb.length, 12); eo.writeUInt32LE(lb.length, 16);
fs.writeFileSync(outPath, Buffer.concat([lb, cb, eo]));
console.log('wrote', outPath, fs.statSync(outPath).size, 'bytes,', rows.length, 'rows');

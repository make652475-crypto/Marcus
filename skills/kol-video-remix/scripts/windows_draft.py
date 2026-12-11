"""Small offline adapter to the already installed VectCutAPI draft library."""
import json
import re
from pathlib import Path
import shutil
import sys
import time
import uuid
import unicodedata


def draft_subtitles(text, duration_us):
    """Keep the delivered SRT untouched; shorten overlapping draft cues only."""
    blocks = [b.splitlines() for b in re.split(r'\n{2,}', text.replace('\r\n', '\n').strip())]
    def milliseconds(value):
        parts = re.fullmatch(r'(\d+):(\d{2}):(\d{2}),(\d{3})', value.strip())
        if not parts:
            raise ValueError('Invalid SRT timestamp')
        h, m, s, ms = map(int, parts.groups())
        return ((h * 60 + m) * 60 + s) * 1000 + ms
    def stamp(ms):
        seconds, ms = divmod(ms, 1000)
        minutes, seconds = divmod(seconds, 60)
        hours, minutes = divmod(minutes, 60)
        return f'{hours:02d}:{minutes:02d}:{seconds:02d},{ms:03d}'
    times = [tuple(milliseconds(t) for t in b[1].split('-->')) for b in blocks]
    changes = []
    for i, (block, (start, end)) in enumerate(zip(blocks, times)):
        next_start = times[i+1][0] if i+1 < len(times) else duration_us // 1000
        clipped_end = min(end, next_start, duration_us // 1000)
        if clipped_end <= start:
            raise ValueError(f'Subtitle {block[0]} has no positive interval within the video')
        if clipped_end != end:
            changes.append({'index': block[0], 'original_end_ms': end, 'draft_end_ms': clipped_end})
            block[1] = f'{stamp(start)} --> {stamp(clipped_end)}'
    return '\n\n'.join('\n'.join(b) for b in blocks) + '\n', changes


def validate_portrait_subtitles(text, duration_us, width, height):
    if width * 16 != height * 9:
        raise ValueError('Prepare a clean 9:16 portrait video before importing; do not blindly crop')
    if not text.strip():
        raise ValueError('Independent editable English subtitles are required')
    normalized, changes = draft_subtitles(text, duration_us)
    previous_start = -1
    for block in re.split(r'\n{2,}', normalized.strip()):
        lines = block.splitlines()
        caption = ' '.join(lines[2:]).strip()
        if not caption or re.search(r'[\u3400-\u9fff]', caption) or not re.search(r'[A-Za-z]', caption):
            raise ValueError('English-only subtitle text required')
        if any(unicodedata.category(c).startswith('P') for c in caption):
            raise ValueError('Remove subtitle punctuation with semantic review before import')
        if len(caption.split()) > 8 or len(caption) > 48:
            raise ValueError('Subtitle too long: split at verified audio phrase boundaries')
        def ms(value):
            h, m, rest = value.strip().split(':'); sec, milli = rest.split(',')
            return ((int(h)*60+int(m))*60+int(sec))*1000+int(milli)
        start, end = [ms(v) for v in lines[1].split('-->')]
        if start < 0 or start < previous_start or end-start > 4000:
            raise ValueError('Subtitle timing invalid or too long: align with actual speech')
        previous_start = start
    return normalized, changes


def main():
    root, video, subtitle, name, drafts_root = sys.argv[1:]
    root, video, drafts_root = Path(root), Path(video), Path(drafts_root)
    sys.path.insert(0, str(root))
    import pyJianYingDraft as draft
    from draft_profiles import get_draft_profile, write_profile_content

    if Path(name).name != name or name in ('', '.', '..'):
        raise ValueError('Invalid draft name')
    if not subtitle:
        raise ValueError('Independent editable English subtitles are required')
    source_material = draft.Video_material('preflight', path=str(video))
    import_text, changes = validate_portrait_subtitles(Path(subtitle).read_text(encoding='utf-8-sig'), source_material.duration, source_material.width, source_material.height)
    profile = get_draft_profile('jianying_pro_10')
    target = drafts_root.resolve() / name
    drafts_root.mkdir(parents=True, exist_ok=True)
    # copytree refuses to overwrite an existing draft.
    shutil.copytree(root / profile.template_dir, target)
    assets = target / 'assets'
    assets.mkdir(exist_ok=True)
    local_video = assets / 'video.mp4'
    shutil.copy2(video, local_video)
    material = draft.Video_material('video', path=str(local_video))
    script = draft.Script_file(1080, 1920)
    script.content['id'] = str(uuid.uuid4()).upper()
    script.content['platform'] = dict(profile.platform)
    script.content['last_modified_platform'] = dict(profile.platform)
    script.add_track(draft.Track_type.video, 'MainVideo')
    script.add_segment(draft.Video_segment(material, draft.Timerange(0, material.duration)), 'MainVideo')
    if subtitle:
        local_subtitle = assets / 'english.srt'
        shutil.copy2(subtitle, local_subtitle)
        (assets / 'draft-subtitles.srt').write_text(import_text, encoding='utf-8')
        (assets / 'subtitle-timing-adjustments.json').write_text(json.dumps(changes, indent=2), encoding='utf-8')
        script.import_srt(import_text, 'EnglishSubtitles', font='SourceHanSansCN_Regular')
    content = json.loads(script.dumps(profile))
    content['canvas_config'].update(width=1080, height=1920, ratio='9:16')
    # Enforce the portrait delivery canvas in every content file.
    written = write_profile_content(profile, target, json.dumps(content, ensure_ascii=False))
    for path in written:
        data = json.loads(path.read_text(encoding='utf-8'))
        if 'canvas_config' not in data:
            continue
        data['canvas_config'].update(width=1080, height=1920, ratio='9:16')
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    meta_path = target / 'draft_meta_info.json'
    meta = json.loads(meta_path.read_text(encoding='utf-8'))
    meta.update(draft_id=content['id'], draft_name=name, draft_fold_path=str(target),
                draft_root_path=str(target.parent), tm_draft_create=int(time.time()*1e6),
                tm_draft_modified=int(time.time()*1e6), tm_duration=material.duration)
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'Offline draft created: {target}')


if __name__ == '__main__':
    main()

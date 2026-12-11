#!/usr/bin/env python3
"""Download videos, English-only subtitles, and optional JianYing drafts."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse


LOCAL_CONFIG_PATH = Path(__file__).resolve().parents[1] / "local-config.json"
LOCAL_CONFIG = json.loads(LOCAL_CONFIG_PATH.read_text(encoding="utf-8")) if LOCAL_CONFIG_PATH.exists() else {}


def tool_path(name: str) -> str:
    configured = LOCAL_CONFIG.get("tools", {}).get(name)
    if configured:
        if not Path(configured).is_file():
            raise FileNotFoundError(f"Configured tool missing: {name}: {configured}")
        return configured
    found = shutil.which(name)
    if not found:
        raise FileNotFoundError(f"Required tool not found: {name}")
    return found


DEFAULT_JY_ROOT = Path(os.environ.get(
    "JY_DRAFTS_ROOT",
    LOCAL_CONFIG.get("projects_root", str(Path.home() / "Movies" / "JianyingPro" / "User Data" / "Projects" / "com.lveditor.draft")),
))
DEFAULT_JY_SKILL_ROOT = Path(os.environ.get(
    "JY_SKILL_ROOT", LOCAL_CONFIG.get("jianying_root", str(Path.home() / ".codex" / "skills" / "jianying-editor"))
)).expanduser()
DEFAULT_JY_PYTHON = Path(os.environ.get(
    "JY_PYTHON", LOCAL_CONFIG.get("jianying_python", str(Path.home() / ".local" / "share" / "jianying-editor-env" / "bin" / "python"))
)).expanduser()
DEFAULT_TZ = dt.timezone(dt.timedelta(hours=8))
DEFAULT_SUBTITLE_REASONING_EFFORT = "low"

URL_RE = re.compile(r"https?://[^\s\"'<>]+")
INVALID_PATH_CHARS_RE = re.compile(r'[\x00-\x1f<>:"/\\|?*]+')


def run(cmd: list[str], *, capture: bool = False) -> subprocess.CompletedProcess[str]:
    cmd = [tool_path(cmd[0]), *cmd[1:]]
    print("+ " + " ".join(quote_arg(part) for part in cmd), flush=True)
    return subprocess.run(
        cmd,
        check=True,
        text=True,
        encoding="utf-8",
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.PIPE if capture else None,
    )


def quote_arg(value: str) -> str:
    if re.search(r"[\s'\"&|()<>;$`\\]", value):
        return "'" + value.replace("'", "'\\''") + "'"
    return value


def require_tool(name: str) -> None:
    tool_path(name)


def ytdlp_base_args(args: argparse.Namespace) -> list[str]:
    cmd = ["yt-dlp", "--ignore-config", "--no-plugin-dirs", "--encoding", "utf-8", "--socket-timeout", "30", "--retries", "2", "--ffmpeg-location", str(Path(tool_path("ffmpeg")).parent)]
    if shutil.which("node"):
        cmd += ["--js-runtimes", "node"]
    browser = str(args.cookies_from_browser or "").strip()
    if browser and browser.lower() not in {"none", "false", "off", "0"}:
        cmd += ["--cookies-from-browser", browser]
    return cmd


def load_links(args: argparse.Namespace) -> list[str]:
    chunks: list[str] = []
    if args.links_file:
        chunks.append(Path(args.links_file).read_text(encoding="utf-8"))
    if args.urls:
        chunks.append("\n".join(args.urls))
    if not chunks and not sys.stdin.isatty():
        chunks.append(sys.stdin.read())
    text = "\n".join(chunks)
    urls = [clean_url(match.group(0)) for match in URL_RE.finditer(text)]
    seen: set[str] = set()
    result: list[str] = []
    for url in urls:
        if url not in seen:
            seen.add(url)
            result.append(url)
    return result


def clean_url(url: str) -> str:
    return url.strip().strip('"').strip("'").rstrip(").,;")


def looks_like_direct_video(url: str) -> bool:
    parsed = urlparse(url)
    path = parsed.path.lower()
    host = parsed.netloc.lower()
    query = parse_qs(parsed.query)
    if "youtube.com" in host or "youtu.be" in host:
        if "youtu.be" in host:
            return bool(path.strip("/"))
        return (path == "/watch" and bool(query.get("v"))) or path.startswith("/shorts/")
    if "instagram.com" in host:
        return any(part in path for part in ("/reel/", "/reels/", "/p/"))
    if "tiktok.com" in host:
        return "/video/" in path
    if "facebook.com" in host or "fb.watch" in host:
        return any(part in path for part in ("/reel/", "/share/r/", "/watch/")) or "fb.watch" in host
    return True


def yt_json(url: str, args: argparse.Namespace) -> dict[str, Any]:
    cmd = [
        *ytdlp_base_args(args),
        "--no-playlist",
        "--dump-single-json",
        "--skip-download",
        url,
    ]
    proc = run(cmd, capture=True)
    return json.loads(proc.stdout)


def creator_name(info: dict[str, Any]) -> str:
    extractor = str(info.get("extractor_key") or info.get("extractor") or "").lower()
    candidates: list[Any]
    if "tiktok" in extractor:
        candidates = [info.get("channel"), info.get("uploader"), info.get("creator"), info.get("uploader_id")]
    else:
        candidates = [info.get("uploader"), info.get("channel"), info.get("creator"), info.get("uploader_id")]
    for value in candidates:
        if isinstance(value, str) and value.strip() and value.strip().upper() != "NA":
            return sanitize_name(value)
    return sanitize_name(str(info.get("id") or "unknown-creator"))


def sanitize_name(value: str) -> str:
    value = INVALID_PATH_CHARS_RE.sub(" ", value)
    value = re.sub(r"\s+", " ", value).strip()
    value = value.strip(" .:")[:80].rstrip(" .")
    if value.split(".")[0].upper() in {"CON", "PRN", "AUX", "NUL", *(f"COM{i}" for i in range(1, 10)), *(f"LPT{i}" for i in range(1, 10))}:
        value = "_" + value
    return value or "unknown-creator"


def unique_project_name(
    date_prefix: str,
    author: str,
    info: dict[str, Any],
    projects_root: Path,
    used_project_names: set[str],
) -> str:
    base_name = f"{date_prefix}-{author}"
    if base_name not in used_project_names and not (projects_root / base_name).exists():
        used_project_names.add(base_name)
        return base_name

    title = sanitize_name(str(info.get("title") or info.get("fulltitle") or info.get("id") or "video"))
    candidates = [f"{base_name} - {title}"]
    video_id = sanitize_name(str(info.get("id") or ""))
    if video_id:
        candidates.append(f"{base_name} - {title} - {video_id}")
        candidates.append(f"{base_name} - {video_id}")

    for candidate in candidates:
        candidate = candidate[:180].rstrip(" .:")
        if candidate and candidate not in used_project_names and not (projects_root / candidate).exists():
            used_project_names.add(candidate)
            return candidate

    suffix = 2
    while True:
        candidate = f"{base_name} - {video_id or 'video'}-{suffix}"
        if candidate not in used_project_names and not (projects_root / candidate).exists():
            used_project_names.add(candidate)
            return candidate
        suffix += 1


def unique_output_stem(
    author: str,
    info: dict[str, Any],
    output_dir: Path,
    used_output_stems: set[str],
    prefer_title: bool,
) -> str:
    base = author
    title = sanitize_name(str(info.get("title") or info.get("fulltitle") or ""))
    video_id = sanitize_name(str(info.get("id") or ""))
    candidates = [f"{author} - {title}" if prefer_title and title else base, base]
    if title:
        candidates.append(f"{author} - {title}")
    if video_id:
        candidates.append(f"{author} - {video_id}")

    seen: set[str] = set()
    for candidate in candidates:
        candidate = candidate[:160].rstrip(" .:")
        if not candidate or candidate in seen:
            continue
        seen.add(candidate)
        if candidate not in used_output_stems and not (output_dir / f"{candidate}.mp4").exists():
            used_output_stems.add(candidate)
            return candidate

    suffix = 2
    while True:
        candidate = f"{base} - {video_id or 'video'}-{suffix}"
        if candidate not in used_output_stems and not (output_dir / f"{candidate}.mp4").exists():
            used_output_stems.add(candidate)
            return candidate
        suffix += 1


def choose_format(info: dict[str, Any]) -> str:
    formats = info.get("formats") or []

    def has_audio(f: dict[str, Any]) -> bool:
        acodec = f.get("acodec")
        if acodec not in (None, "none"):
            return True
        if f.get("vcodec") not in (None, "none"):
            return False
        audio_hint = " ".join(
            str(f.get(key) or "").lower()
            for key in ("format_id", "format_note", "resolution")
        )
        return "audio" in audio_hint

    video_formats = [
        f
        for f in formats
        if f.get("vcodec") not in (None, "none") and f.get("format_id")
    ]
    video_only = [
        f
        for f in video_formats
        if f.get("acodec") in (None, "none")
    ]
    audio_only = [
        f
        for f in formats
        if has_audio(f) and f.get("vcodec") in (None, "none") and f.get("format_id")
    ]
    combined = [
        f
        for f in video_formats
        if f.get("acodec") not in (None, "none")
    ]

    def video_score(f: dict[str, Any]) -> tuple[float, float, float, float, float, float]:
        height = number(f.get("height"))
        width = number(f.get("width"))
        fps = number(f.get("fps"))
        tbr = number(f.get("tbr")) or number(f.get("vbr"))
        filesize = number(f.get("filesize")) or number(f.get("filesize_approx"))
        vcodec = str(f.get("vcodec", "")).lower()
        if vcodec.startswith("avc") or vcodec == "h264":
            codec_rank = 3
        elif vcodec.startswith("av01"):
            codec_rank = 2
        elif vcodec.startswith("vp9"):
            codec_rank = 1
        else:
            codec_rank = 0
        return (height, width, fps, codec_rank, -filesize, tbr)

    def audio_score(f: dict[str, Any]) -> tuple[float, float, float, float, float]:
        note = str(f.get("format_note") or "").lower()
        language = str(f.get("language") or "").lower()
        info_language = str(info.get("language") or "").lower()
        language_matches = 1 if info_language and (language == info_language or language.split("-")[0] == info_language.split("-")[0]) else 0
        original_bonus = number(f.get("language_preference"))
        if "original" in note:
            original_bonus += 10
        if "default" in note:
            original_bonus += 2
        non_drc = 0 if "drc" in note or str(f.get("format_id") or "").endswith("-drc") else 1
        abr = number(f.get("abr")) or number(f.get("tbr"))
        asr = number(f.get("asr"))
        return (original_bonus, language_matches, non_drc, abr, asr)

    if video_only and audio_only:
        best_video = max(video_only, key=video_score)
        best_audio = max(audio_only, key=audio_score)
        return f"{best_video['format_id']}+{best_audio['format_id']}"
    if combined:
        return str(max(combined, key=video_score)["format_id"])
    if video_formats:
        return str(max(video_formats, key=video_score)["format_id"])
    return "bv*+ba/b"


def number(value: Any) -> float:
    try:
        if value is None:
            return 0
        return float(value)
    except (TypeError, ValueError):
        return 0


def download(url: str, info: dict[str, Any], raw_dir: Path, index: int, args: argparse.Namespace) -> Path:
    fmt = choose_format(info)
    outtmpl = str(raw_dir / f"{index:02d}.%(ext)s")
    cmd = [
        *ytdlp_base_args(args),
        "--no-playlist",
        "--concurrent-fragments",
        str(args.concurrent_fragments),
        "-f",
        fmt,
        "--merge-output-format",
        "mp4",
        "--remux-video",
        "mp4",
        "--sleep-requests",
        str(args.sleep_requests),
        "--force-overwrites",
        "-o",
        outtmpl,
    ]
    if args.sleep_interval:
        cmd += ["--sleep-interval", str(args.sleep_interval)]
    if args.max_sleep_interval:
        cmd += ["--max-sleep-interval", str(args.max_sleep_interval)]
    cmd.append(url)
    run(cmd)
    candidates = sorted(raw_dir.glob(f"{index:02d}.*"))
    candidates = [path for path in candidates if path.suffix.lower() in {".mp4", ".mov", ".m4v", ".mkv", ".webm"}]
    if not candidates:
        raise RuntimeError(f"Download produced no media for {url}")
    return candidates[0]


def subtitle_track_languages(track_map: dict[str, Any]) -> list[str]:
    langs: list[str] = []
    for lang, formats in track_map.items():
        if lang == "live_chat" or not isinstance(formats, list):
            continue
        if any(isinstance(item, dict) and item.get("ext") in {"srt", "vtt", "ttml", "srv3", "json3"} for item in formats):
            langs.append(str(lang))
    return langs


def choose_subtitle_language(info: dict[str, Any]) -> str | None:
    # Prefer manual English, then automatic English; never fall back to another language.
    for key in ("subtitles", "automatic_captions"):
        candidates = subtitle_track_languages(info.get(key) or {})
        english = [lang for lang in candidates if lang.lower() == "en" or lang.lower().startswith("en-")]
        for preferred in ("en-orig", "en", "en-US", "en-GB"):
            if preferred in english:
                return preferred
        if english:
            return sorted(english)[0]
    return None


def download_subtitle(
    url: str,
    info: dict[str, Any],
    subtitle_dir: Path,
    index: int,
    args: argparse.Namespace,
) -> tuple[Path | None, str]:
    lang = choose_subtitle_language(info)
    if not lang:
        return None, "English subtitle unavailable: cannot create English captions from reported tracks"

    subtitle_dir.mkdir(parents=True, exist_ok=True)
    outtmpl = str(subtitle_dir / f"{index:02d}.%(ext)s")
    cmd = [
        *ytdlp_base_args(args),
        "--no-playlist",
        "--skip-download",
        "--write-subs",
        "--write-auto-subs",
        "--sub-langs",
        lang,
        "--sub-format",
        "srt/best",
        "--convert-subs",
        "srt",
        "--sleep-subtitles",
        str(args.sleep_subtitles),
        "--sleep-requests",
        str(args.sleep_requests),
        "--force-overwrites",
        "-o",
        outtmpl,
        url,
    ]
    if args.sleep_interval:
        cmd += ["--sleep-interval", str(args.sleep_interval)]
    if args.max_sleep_interval:
        cmd += ["--max-sleep-interval", str(args.max_sleep_interval)]

    try:
        run(cmd)
    except subprocess.CalledProcessError as exc:
        return None, f"subtitle download failed for {lang}: {exc}"

    candidates = sorted(subtitle_dir.glob(f"{index:02d}.*.srt"))
    if not candidates:
        return None, f"subtitle download reported success for {lang}, but no SRT was created"
    return candidates[0], f"downloaded {lang}"


def parse_srt_blocks(text: str) -> list[list[str]]:
    text = text.replace("\r\n", "\n").replace("\r", "\n").strip("\ufeff\n ")
    if not text:
        return []
    return [block.split("\n") for block in re.split(r"\n{2,}", text) if block.strip()]


def clean_model_srt(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n").strip()
    if text.startswith("```"):
        lines = text.split("\n")
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].startswith("```"):
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    lines = text.split("\n")
    first = 0
    while first < len(lines) and not re.fullmatch(r"\d+", lines[first].strip()):
        first += 1
    if first:
        lines = lines[first:]
    return "\n".join(lines).strip() + "\n"


def prepare_english_subtitle(source_subtitle: Path, output: Path) -> tuple[Path | None, str]:
    text = source_subtitle.read_text(encoding="utf-8-sig")
    blocks = parse_srt_blocks(text)
    if not blocks or any(len(block) < 3 or "-->" not in block[1] for block in blocks):
        return None, "English subtitle validation failed: invalid or empty SRT"
    content = "\n".join("\n".join(block[2:]) for block in blocks)
    if re.search(r"[\u3400-\u9fff]", content):
        return None, "English subtitle validation failed: Chinese text present; review source track"
    if not re.search(r"[A-Za-z]", content):
        return None, "English subtitle validation failed: no English text"
    output.write_text(text, encoding="utf-8")
    return output, "English-only subtitle prepared; no translation added"


def ffprobe_streams(path: Path) -> list[dict[str, Any]]:
    proc = run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "stream=index,codec_type,codec_name,width,height,avg_frame_rate",
            "-of",
            "json",
            str(path),
        ],
        capture=True,
    )
    return json.loads(proc.stdout).get("streams", [])


def ffprobe_duration(path: Path) -> float:
    proc = run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=nw=1:nk=1",
            str(path),
        ],
        capture=True,
    )
    return float(proc.stdout.strip() or 0)


def codecs(path: Path) -> tuple[str, str | None, str]:
    streams = ffprobe_streams(path)
    video = next((s for s in streams if s.get("codec_type") == "video"), {})
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
    resolution = ""
    if video.get("width") and video.get("height"):
        resolution = f"{video['width']}x{video['height']}"
    return str(video.get("codec_name") or ""), str(audio.get("codec_name")) if audio else None, resolution


def convert_or_copy(raw: Path, final_path: Path) -> tuple[str, str | None, str, float]:
    vcodec, acodec, resolution = codecs(raw)
    raw_size = raw.stat().st_size
    if vcodec == "h264" and (acodec in ("aac", None)):
        shutil.copy2(raw, final_path)
        ratio = final_path.stat().st_size / raw_size
        return vcodec, acodec, resolution, ratio

    duration = max(ffprobe_duration(raw), 1.0)
    total_kbps = int((raw_size * 8 * 9.0) / (duration * 1000))
    total_kbps = max(1800, min(total_kbps, 16000))
    audio_kbps = 160 if acodec else 0
    video_kbps = max(1500, total_kbps - audio_kbps)
    cmd = [
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-i",
        str(raw),
        "-map",
        "0:v:0",
    ]
    if acodec:
        cmd += ["-map", "0:a:0"]
    cmd += [
        "-c:v",
        "libx264",
        "-preset",
        "medium",
        "-profile:v",
        "high",
        "-pix_fmt",
        "yuv420p",
        "-b:v",
        f"{video_kbps}k",
        "-maxrate",
        f"{video_kbps}k",
        "-bufsize",
        f"{video_kbps * 2}k",
    ]
    if acodec:
        cmd += ["-c:a", "aac", "-b:a", f"{audio_kbps}k"]
    cmd += ["-movflags", "+faststart", str(final_path)]
    run(cmd)
    ratio = final_path.stat().st_size / raw_size
    if ratio > 10:
        raise RuntimeError(f"Converted file exceeded 10x source size: {final_path} ({ratio:.2f}x)")
    vcodec, acodec, resolution = codecs(final_path)
    return vcodec, acodec, resolution, ratio


def create_jianying_draft(
    video_path: Path,
    subtitle_path: Path | None,
    project_name: str,
    drafts_root: Path,
    skill_root: Path,
    python_path: Path,
) -> Path:
    """Create a JianYing Pro draft containing the video and optional SRT."""
    if (skill_root / "pyJianYingDraft").is_dir():
        helper = Path(__file__).with_name("windows_draft.py")
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"
        env["PATH"] = str(Path(tool_path("ffprobe")).parent) + os.pathsep + env.get("PATH", "")
        subprocess.run([str(python_path), str(helper), str(skill_root), str(video_path), str(subtitle_path or ""), project_name, str(drafts_root)], check=True, env=env)
        return drafts_root / project_name
    raise RuntimeError('Legacy backend does not enforce 9:16 and editable English short captions; use the compatible VectCutAPI backend')


def print_final_report(summary_rows: list[list[str]], skipped_links: list[str], staging_dir: Path) -> None:
    ok_rows = [row for row in summary_rows if row[0] == "ok"]
    failed_rows = [row for row in summary_rows if row[0] != "ok"]

    print(f"\nReport: {len(ok_rows)} ok, {len(failed_rows)} failed")
    if skipped_links:
        print("Skipped non-video URLs:")
        for url in skipped_links:
            print(f"- {url}")

    if ok_rows:
        print("Created media / drafts:")
        for row in ok_rows:
            _, author, url, source_video, source_subtitle, draft_path, vcodec, acodec, resolution, ratio, note = row
            print(f"- {author}")
            print(f"  URL: {url}")
            print(f"  Video: {source_video}")
            if source_subtitle:
                print(f"  English SRT: {source_subtitle}")
            else:
                print("  English SRT: none")
            print(f"  JianYing draft: {draft_path or 'none'}")
            print(f"  Media: {vcodec}/{acodec}, {resolution}, {ratio}")
            print(f"  Note: {note}")

    if failed_rows:
        print("Failed URLs:")
        for row in failed_rows:
            url = row[2] if len(row) > 2 else ""
            note = row[10] if len(row) > 10 else row[-1]
            print(f"- {url}: {note}")

    print(f"Staging folder: {staging_dir}")


def today_strings(date_override: str | None) -> tuple[str, str]:
    if date_override:
        if not re.fullmatch(r"\d{6}", date_override):
            raise SystemExit("--date must be YYMMDD")
        return date_override, date_override[2:6]
    now = dt.datetime.now(DEFAULT_TZ)
    return now.strftime("%y%m%d"), now.strftime("%m%d")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("urls", nargs="*", help="Video URLs")
    parser.add_argument("--doctor", action="store_true", help="Check configured local tools and draft backend without downloading")
    parser.add_argument("--links-file", help="Text file containing URLs")
    parser.add_argument("--date", help="YYMMDD project date prefix; default is today in Asia/Shanghai")
    parser.add_argument("--download-only", action="store_true", help="Only write final media/subtitles to --output-dir")
    parser.add_argument("--output-dir", help="Final output directory for --download-only; default is ~/Downloads")
    parser.add_argument("--staging-dir", help="Working directory; default is ~/Downloads/MMDD-video-download")
    parser.add_argument("--projects-root", default=str(DEFAULT_JY_ROOT), help="JianYing draft root")
    parser.add_argument("--jianying-root", default=str(DEFAULT_JY_SKILL_ROOT), help="jianying-editor skill root")
    parser.add_argument("--jianying-python", default=str(DEFAULT_JY_PYTHON), help="Python executable for JianYing skill")
    parser.add_argument("--cookies-from-browser", default=os.environ.get("YTDLP_COOKIES_FROM_BROWSER", "none"))
    parser.add_argument("--skip-subtitles", action="store_true", help="Do not attempt English SRT subtitle download")
    parser.add_argument("--sleep-subtitles", type=float, default=5, help="Seconds to sleep before each subtitle download")
    parser.add_argument("--sleep-requests", type=float, default=1, help="Seconds to sleep between yt-dlp subtitle requests")
    parser.add_argument("--sleep-interval", type=float, default=10, help="Minimum seconds to sleep before each yt-dlp download")
    parser.add_argument("--max-sleep-interval", type=float, default=20, help="Maximum seconds to sleep before each yt-dlp download")
    parser.add_argument("--concurrent-fragments", type=int, default=4, help="Fragments to download concurrently within one media file")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--delete-staging", action="store_true")
    group.add_argument("--keep-staging", action="store_true")
    args = parser.parse_args()

    for tool in ("yt-dlp", "ffmpeg", "ffprobe"):
        require_tool(tool)

    if args.doctor:
        for name in ("yt-dlp", "ffmpeg", "ffprobe"):
            print(f"{name}: {tool_path(name)}")
        if not Path(args.jianying_python).is_file() or not (Path(args.jianying_root) / "pyJianYingDraft").is_dir():
            raise SystemExit("Configured Windows draft backend missing")
        print(f"Draft backend: {args.jianying_root}")
        print(f"Draft output: {args.projects_root}")
        return 0

    date_prefix, mmdd = today_strings(args.date)
    staging_dir = Path(args.staging_dir).expanduser() if args.staging_dir else Path.home() / "Downloads" / f"{mmdd}-video-download-{dt.datetime.now().strftime('%H%M%S%f')}"
    staging_dir = staging_dir.resolve()
    if staging_dir.exists():
        raise SystemExit("Staging directory already exists; choose a new --staging-dir to preserve previous work")
    if not args.download_only and (not Path(args.jianying_python).is_file() or not Path(args.jianying_root).is_dir()):
        raise SystemExit("Draft backend unavailable; configure it or use --download-only")
    raw_dir = staging_dir / "_raw"
    final_dir = (Path(args.output_dir).expanduser() if args.download_only and args.output_dir else Path.home() / "Downloads") if args.download_only else staging_dir / "final"
    subtitle_dir = staging_dir / "_subtitles"
    if args.delete_staging:
        if not args.download_only and not (Path(args.jianying_root) / "pyJianYingDraft").is_dir():
            raise SystemExit("Legacy draft backend references staging media; do not use --delete-staging")
        outputs = [final_dir] if args.download_only else [Path(args.projects_root).expanduser()]
        if any(output.resolve().is_relative_to(staging_dir) for output in outputs):
            raise SystemExit("--delete-staging would delete final outputs; choose an output directory outside staging")
    raw_dir.mkdir(parents=True, exist_ok=True)
    final_dir.mkdir(parents=True, exist_ok=True)
    subtitle_dir.mkdir(parents=True, exist_ok=True)

    loaded_links = load_links(args)
    skipped_links = [url for url in loaded_links if not looks_like_direct_video(url)]
    links = [url for url in loaded_links if looks_like_direct_video(url)]
    for skipped in skipped_links:
        print(f"Skipped non-video URL: {skipped}", flush=True)
    if not links:
        raise SystemExit("No direct video URLs found.")

    projects_root = Path(args.projects_root).expanduser()
    jianying_root = Path(args.jianying_root).expanduser()
    jianying_python = Path(args.jianying_python).expanduser()
    summary_rows: list[list[str]] = []
    used_project_names: set[str] = set()
    used_output_stems: set[str] = set()

    for index, url in enumerate(links, start=1):
        print(f"\n=== {index}/{len(links)} {url} ===", flush=True)
        try:
            info = yt_json(url, args)
            author = creator_name(info)
            raw = download(url, info, raw_dir, index, args)
            output_stem = unique_output_stem(author, info, final_dir, used_output_stems, args.download_only)
            final_video = final_dir / f"{output_stem}.mp4"
            vcodec, acodec, resolution, ratio = convert_or_copy(raw, final_video)
            staged_english_subtitle: Path | None = None
            subtitle_note = "skipped"
            if not args.skip_subtitles:
                source_subtitle, subtitle_note = download_subtitle(url, info, subtitle_dir, index, args)
                if source_subtitle:
                    staged_subtitle = final_dir / f"{output_stem}.en.srt"
                    staged_english_subtitle, translation_note = prepare_english_subtitle(
                        source_subtitle,
                        staged_subtitle,
                    )
                    subtitle_note = f"{subtitle_note}; {translation_note}"

            if args.download_only:
                source_video = final_video
                source_subtitle = str(staged_english_subtitle) if staged_english_subtitle else ""
                project_path_text = ""
            else:
                project_name = unique_project_name(date_prefix, author, info, projects_root, used_project_names)
                source_video = final_video
                source_subtitle = str(staged_english_subtitle) if staged_english_subtitle else ""
                project_path = create_jianying_draft(
                    final_video,
                    staged_english_subtitle,
                    project_name,
                    projects_root,
                    jianying_root,
                    jianying_python,
                )
                project_path_text = str(project_path)
                if (jianying_root / "pyJianYingDraft").is_dir():
                    source_video = project_path / "assets" / "video.mp4"
                    source_subtitle = str(project_path / "assets" / "english.srt") if staged_english_subtitle else ""

            summary_rows.append(
                [
                    "ok",
                    author,
                    url,
                    str(source_video),
                    source_subtitle,
                    project_path_text,
                    vcodec,
                    acodec or "none",
                    resolution,
                    f"{ratio:.2f}x",
                    subtitle_note,
                ]
            )
            if acodec is None:
                print(f"WARNING: no audio track in final file for {author}: {url}", flush=True)
        except Exception as exc:  # noqa: BLE001
            summary_rows.append(["failed", "", url, "", "", "", "", "", "", "", str(exc)])
            print(f"ERROR: {url}: {exc}", file=sys.stderr, flush=True)

    ok_count = sum(1 for row in summary_rows if row[0] == "ok")
    failed_count = len(summary_rows) - ok_count
    print_final_report(summary_rows, skipped_links, staging_dir)
    incomplete_subtitles = any("failed" in row[-1] or "cannot create" in row[-1] for row in summary_rows)
    if args.delete_staging and failed_count == 0 and not incomplete_subtitles:
        shutil.rmtree(staging_dir)
        print(f"Deleted staging folder: {staging_dir}")
    elif args.delete_staging:
        print(f"Kept staging folder because failures occurred: {staging_dir}")
    else:
        print(f"Kept staging folder: {staging_dir}")
    return 0 if failed_count == 0 and not incomplete_subtitles else 1


if __name__ == "__main__":
    raise SystemExit(main())

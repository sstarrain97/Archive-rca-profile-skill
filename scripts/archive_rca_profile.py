#!/usr/bin/env python3
"""Create a faithful offline archive of a 2024 RCA student profile."""

from __future__ import annotations

import argparse
import html as html_lib
import json
import re
import shutil
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

SITE = "https://2024.rca.ac.uk"
SHARED = {
    "assets/css/theme.min.css": f"{SITE}/wp-content/themes/rca-main/css/theme.min.css?ver=1760358116",
    "assets/css/dashicons.min.css": f"{SITE}/wp-includes/css/dashicons.min.css?ver=7.0.2",
    "assets/js/jquery.min.js": f"{SITE}/wp-includes/js/jquery/jquery.min.js?ver=3.7.1",
    "assets/js/theme.js": f"{SITE}/wp-content/themes/rca-main/js/theme.js?ver=1765782679",
    "assets/js/splide.min.js": f"{SITE}/wp-content/themes/rca-main/js/splide.min.js?ver=4.0.0",
    "assets/js/parvus.min.js": f"{SITE}/wp-content/themes/rca-main/js/parvus.min.js?ver=2.5.3",
    "assets/fonts/SourceSans3-VariableFont_wght.ttf": f"{SITE}/wp-content/themes/rca-main/fonts/SourceSans3-VariableFont_wght.ttf",
    "assets/fonts/SourceSans3-Italic-VariableFont_wght.ttf": f"{SITE}/wp-content/themes/rca-main/fonts/SourceSans3-Italic-VariableFont_wght.ttf",
    "assets/img/logo-white.svg": f"{SITE}/wp-content/themes/rca-main/img/logo-white.svg",
}
UA = "Mozilla/5.0 (compatible; Codex RCA personal archive)"


def fetch(url: str, destination: Path, retries: int = 4) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists() and destination.stat().st_size > 0:
        return
    last_error: Exception | None = None
    for attempt in range(retries):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(request, timeout=45) as response:
                data = response.read()
            if not data:
                raise RuntimeError("empty response")
            temporary = destination.with_suffix(destination.suffix + ".part")
            temporary.write_bytes(data)
            temporary.replace(destination)
            return
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError, RuntimeError, ValueError) as exc:
            last_error = exc
            if attempt + 1 < retries:
                time.sleep(2**attempt)
    raise RuntimeError(f"Failed to download {url}: {last_error}")


def attr(tag: str, name: str) -> str | None:
    match = re.search(rf"\b{name}\s*=\s*([\"'])(.*?)\1", tag, flags=re.I | re.S)
    return html_lib.unescape(match.group(2)) if match else None


def media_key(url: str) -> str:
    path = urllib.parse.unquote(urllib.parse.urlsplit(url).path)
    suffix = Path(path).suffix.lower()
    stem = path[: -len(suffix)] if suffix else path
    stem = re.sub(r"-\d+x\d+$", "", stem)
    return stem + suffix


def safe_name(url: str) -> str:
    name = Path(urllib.parse.unquote(urllib.parse.urlsplit(url).path)).name
    name = re.sub(r"[^\w.()\-]+", "-", name, flags=re.UNICODE).strip("-")
    return name or "asset"


def remove_remote_scripts_and_styles(document: str) -> str:
    document = re.sub(
        r"<script\b[^>]*\bsrc=[\"']https?://[^>]*>\s*</script>",
        "",
        document,
        flags=re.I | re.S,
    )
    document = re.sub(
        r"<link\b[^>]*rel=[\"']stylesheet[\"'][^>]*>",
        "",
        document,
        flags=re.I | re.S,
    )

    markers = ("googletagmanager", "beehiveDataLayer", "Optanon", "OneTrust")

    def filter_inline(match: re.Match[str]) -> str:
        block = match.group(0)
        return "" if any(marker.lower() in block.lower() for marker in markers) else block

    return re.sub(r"<script\b(?![^>]*\bsrc=)[^>]*>.*?</script>", filter_inline, document, flags=re.I | re.S)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("url")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    parsed = urllib.parse.urlsplit(args.url)
    if parsed.hostname != "2024.rca.ac.uk" or "/profile/" not in parsed.path:
        parser.error("URL must be a 2024.rca.ac.uk student /profile/ page")

    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    source_path = output / "original-source.html"
    fetch(args.url, source_path)
    document = source_path.read_text(encoding="utf-8")

    title_match = re.search(r"<h1[^>]*>(.*?)</h1>", document, flags=re.I | re.S)
    profile_name = re.sub(r"<[^>]+>", "", title_match.group(1)).strip() if title_match else parsed.path.rstrip("/").split("/")[-1]

    failures: list[str] = []
    for relative, url in SHARED.items():
        try:
            fetch(url, output / relative)
        except RuntimeError as exc:
            failures.append(str(exc))

    exact_map: dict[str, str] = {
        f"{SITE}/wp-content/themes/rca-main/img/logo-white.svg": "assets/img/logo-white.svg",
        f"{SITE}/wp-content/themes/rca-main/fonts/SourceSans3-VariableFont_wght.ttf": "assets/fonts/SourceSans3-VariableFont_wght.ttf",
        f"{SITE}/wp-content/themes/rca-main/fonts/SourceSans3-Italic-VariableFont_wght.ttf": "assets/fonts/SourceSans3-Italic-VariableFont_wght.ttf",
    }
    display_by_key: dict[str, str] = {}
    full_count = 0

    profile_tag_match = re.search(r"<img\b[^>]*class=[\"'][^\"']*profile-single__img-profile[^\"']*[\"'][^>]*>", document, flags=re.I | re.S)
    if profile_tag_match:
        profile_url = attr(profile_tag_match.group(0), "src")
        if profile_url:
            local = f"assets/img/{safe_name(profile_url)}"
            try:
                fetch(profile_url, output / local)
                exact_map[profile_url] = local
                display_by_key[media_key(profile_url)] = local
            except RuntimeError as exc:
                failures.append(str(exc))

    figures = re.findall(
        r"<a\b[^>]*href=([\"'])([^\"']+)\1[^>]*class=([\"'])[^\"']*splide__lightbox-link[^\"']*\3[^>]*>\s*(<img\b[^>]*class=[\"'][^\"']*splide__figure-img[^\"']*[\"'][^>]*>)",
        document,
        flags=re.I | re.S,
    )
    if not figures:
        failures.append("No profile gallery figures were found")

    for _, full_url_raw, _, image_tag in figures:
        full_url = html_lib.unescape(full_url_raw)
        display_url = attr(image_tag, "src")
        if not display_url:
            continue
        display_local = f"assets/img/display-{safe_name(display_url)}"
        full_local = f"assets/img/full-{safe_name(full_url)}"
        try:
            fetch(display_url, output / display_local)
            exact_map[display_url] = display_local
            display_by_key[media_key(display_url)] = display_local
        except RuntimeError as exc:
            failures.append(str(exc))
        try:
            fetch(full_url, output / full_local)
            exact_map[full_url] = full_local
            full_count += 1
        except RuntimeError as exc:
            failures.append(str(exc))

    document = remove_remote_scripts_and_styles(document)
    document = re.sub(r"\s+srcset=([\"']).*?\1", "", document, flags=re.I | re.S)
    document = re.sub(r"\s+sizes=([\"']).*?\1", "", document, flags=re.I | re.S)

    remote_asset = re.compile(r"https://2024\.rca\.ac\.uk/(?:files|wp-content/themes/rca-main)/(?:[^\"'<>\s]+)")

    def localise(match: re.Match[str]) -> str:
        url = html_lib.unescape(match.group(0))
        if url in exact_map:
            return exact_map[url]
        return display_by_key.get(media_key(url), match.group(0))

    document = remote_asset.sub(localise, document)
    head_assets = (
        '<link rel="stylesheet" href="assets/css/dashicons.min.css">\n'
        '<link rel="stylesheet" href="assets/css/theme.min.css">\n'
        '<script src="assets/js/jquery.min.js"></script>\n'
    )
    body_assets = (
        '<script src="assets/js/theme.js"></script>\n'
        '<script src="assets/js/splide.min.js"></script>\n'
        '<script src="assets/js/parvus.min.js"></script>\n'
    )
    document = re.sub(r"</head>", head_assets + "</head>", document, count=1, flags=re.I)
    document = re.sub(r"</body>", body_assets + "</body>", document, count=1, flags=re.I)
    (output / "index.html").write_text(document, encoding="utf-8")

    remaining_images = re.findall(r"(?:src|href)=[\"'](https://2024\.rca\.ac\.uk/files/[^\"']+)", document, flags=re.I)
    manifest = {
        "profile_name": profile_name,
        "source_url": args.url,
        "project_count": len(figures),
        "full_resolution_count": full_count,
        "remaining_remote_profile_images": remaining_images,
        "failures": failures,
    }
    (output / "archive-manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (output / "README.txt").write_text(
        f"{profile_name} — RCA Student Profile 2024\nFaithful offline archive\n\n"
        "重要 / IMPORTANT: 必须先完整解压 ZIP / EXTRACT THE ZIP FIRST\n\n"
        "Windows：右键 ZIP → 全部解压 (Extract All) → 打开解压后的文件夹 → 双击 index.html。\n"
        "macOS：双击 ZIP 完成解压 → 打开新生成的文件夹 → 双击 index.html。\n\n"
        "不要在 ZIP 压缩包内部直接打开 index.html。浏览器地址栏中不应出现 .zip 或 "
        "AppData/Local/Temp。请始终让 index.html 与 assets 文件夹保持在一起。\n\n"
        "Windows: Right-click the ZIP, choose Extract All, open the extracted folder, then open index.html.\n"
        "macOS: Double-click the ZIP to extract it, open the new folder, then open index.html.\n"
        "Do not open index.html from inside the ZIP. Keep index.html and the assets folder together.\n\n"
        "Open index.html in a modern browser. Analytics and cookie-consent services were removed.\n\n"
        f"Original URL:\n{args.url}\n",
        encoding="utf-8",
    )
    source_path.unlink(missing_ok=True)

    print(json.dumps(manifest, indent=2, ensure_ascii=False))
    if failures or remaining_images:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

**English** | [中文](README.zh-CN.md)

# Faithful RCA Student Profile Archive

This personal Codex skill creates a faithful offline copy of a **2024 Royal College of Art student Profile page**. It preserves the original site instead of rebuilding an approximation, so the page remains browsable after the live site is removed.

## What it preserves

- Original RCA HTML structure and responsive layout
- Official theme CSS, Source Sans fonts, and interface icons
- Student name, programme, biography, and contact details
- Portrait, every project image, and full-resolution originals
- Carousels, click-to-enlarge lightboxes, and external links

Analytics, advertising trackers, and cookie pop-ups are removed.

## How to use it

```text
Use $archive-rca-profile to create a faithful offline archive of:
https://2024.rca.ac.uk/.../profile/student-name/
```

Each archive is normally saved as a `student-slug-rca-profile` folder. Move, back up, or compress the complete folder; never send `index.html` alone.

## Important: extract the ZIP completely before opening

Do not open `index.html` from a ZIP preview or a Windows compressed folder. The browser may read the HTML but fail to load its CSS, fonts, scripts, and images, producing an unstyled navigation list with broken images. This is an extraction problem, not a Windows compatibility problem.

### Windows

1. Save the ZIP to the computer.
2. Right-click it and choose **Extract All**.
3. Open the newly extracted folder.
4. Double-click `index.html`.
5. Confirm that the address bar does not contain `.zip` or `AppData/Local/Temp`.

### macOS

1. Double-click the ZIP and wait for the extracted folder to appear.
2. Open the new folder.
3. Double-click `index.html`.

If the browser still restricts local scripts after extraction, start a local server inside the extracted folder:

```text
Windows: py -m http.server 8000
macOS:   python3 -m http.server 8000
```

Then visit `http://localhost:8000/`.

## Acceptance criteria

1. The name, programme, portrait, and About content are correct.
2. The project count matches the live page.
3. Display images and full-resolution originals are saved locally.
4. The live and offline layouts match at the same viewport size.
5. Carousels, lightboxes, and external-link icons work.
6. Core pages and images remain available offline.
7. A freshly extracted ZIP works on Windows and macOS.
8. The HTML contains no machine-specific absolute asset paths.

## Skill location

```text
~/.codex/skills/archive-rca-profile/
```

`SKILL.md` is the required Codex entry filename and cannot be renamed. The Chinese display name remains “RCA学生个人介绍信息离线归档”.

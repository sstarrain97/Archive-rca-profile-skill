# RCA 学生 Profile 忠实离线归档 / Faithful RCA Student Profile Archive

## 中文

这是一个用于保存 **2024 年 Royal College of Art（RCA）学生 Profile 页面**的个人 Codex skill。它会尽量忠实保存官网原始页面，而不是重新制作近似网页，使页面在官网下线后仍可离线浏览。

### 可以保存什么

- RCA 官网原始 HTML 结构和响应式排版
- 官方主题 CSS、Source Sans 字体和界面图标
- 学生姓名、专业、个人介绍和联系方式
- 个人照片、全部项目展示图和高清原图
- 图片轮播、点击放大灯箱和外部链接

统计分析、广告追踪和 Cookie 弹窗不会保留。

### 如何使用

```text
用 $archive-rca-profile 忠实归档这个页面：
https://2024.rca.ac.uk/.../profile/学生名字/
```

每份归档通常保存为 `学生网址名称-rca-profile` 文件夹。必须整体移动、备份或压缩该文件夹，不能只发送 `index.html`。

### 重要：收到 ZIP 后必须先完整解压

不能在 ZIP 预览窗口或 Windows“压缩文件夹”内部直接打开 `index.html`。否则浏览器通常只能读取 HTML，无法读取 CSS、字体、脚本和图片，页面会显示为没有排版的长菜单并出现破损图片。这不是 Windows 不兼容，而是文件尚未完整解压。

Windows：

1. 把 ZIP 保存到电脑。
2. 右键 ZIP，选择“全部解压…”或 “Extract All…”。
3. 打开解压后新生成的文件夹。
4. 双击其中的 `index.html`。
5. 确认地址栏中没有 `.zip` 或 `AppData/Local/Temp`。

macOS：

1. 双击 ZIP，等待系统生成解压后的文件夹。
2. 打开新文件夹。
3. 双击其中的 `index.html`。

如果完整解压后浏览器仍限制本地脚本，可在解压目录启动服务器：

```text
Windows: py -m http.server 8000
macOS:   python3 -m http.server 8000
```

然后访问 `http://localhost:8000/`。

### 验收标准

1. 姓名、专业、照片和 About 内容正确。
2. 项目数量与官网一致。
3. 展示图和高清原图均已保存。
4. 官网与本地页面在相同窗口尺寸下排版一致。
5. 轮播、灯箱和外链图标正常。
6. 断网后仍能访问核心页面和图片。
7. ZIP 在全新目录中解压后可在 Windows 和 macOS 使用。
8. HTML 不包含电脑专属的绝对资源路径。

## English

This personal Codex skill creates a faithful offline copy of a **2024 Royal College of Art student Profile page**. It preserves the original site instead of rebuilding an approximation, so the page remains browsable after the live site is removed.

### What it preserves

- Original RCA HTML structure and responsive layout
- Official theme CSS, Source Sans fonts, and interface icons
- Student name, programme, biography, and contact details
- Portrait, every project image, and full-resolution originals
- Carousels, click-to-enlarge lightboxes, and external links

Analytics, advertising trackers, and cookie pop-ups are removed.

### How to use it

```text
Use $archive-rca-profile to create a faithful offline archive of:
https://2024.rca.ac.uk/.../profile/student-name/
```

Each archive is normally saved as a `student-slug-rca-profile` folder. Move, back up, or compress the complete folder; never send `index.html` alone.

### Important: extract the ZIP completely before opening

Do not open `index.html` from a ZIP preview or a Windows compressed folder. The browser may read the HTML but fail to load its CSS, fonts, scripts, and images, producing an unstyled navigation list with broken images. This is an extraction problem, not a Windows compatibility problem.

Windows:

1. Save the ZIP to the computer.
2. Right-click it and choose **Extract All**.
3. Open the newly extracted folder.
4. Double-click `index.html`.
5. Confirm that the address bar does not contain `.zip` or `AppData/Local/Temp`.

macOS:

1. Double-click the ZIP and wait for the extracted folder to appear.
2. Open the new folder.
3. Double-click `index.html`.

If the browser still restricts local scripts after extraction, start a local server inside the extracted folder:

```text
Windows: py -m http.server 8000
macOS:   python3 -m http.server 8000
```

Then visit `http://localhost:8000/`.

### Acceptance criteria

1. The name, programme, portrait, and About content are correct.
2. The project count matches the live page.
3. Display images and full-resolution originals are saved locally.
4. The live and offline layouts match at the same viewport size.
5. Carousels, lightboxes, and external-link icons work.
6. Core pages and images remain available offline.
7. A freshly extracted ZIP works on Windows and macOS.
8. The HTML contains no machine-specific absolute asset paths.

## Skill location / Skill 文件位置

```text
~/.codex/skills/archive-rca-profile/
```

`SKILL.md` is the required Codex entry filename and cannot be renamed. The Chinese display name remains “RCA学生个人介绍信息离线归档”.
`SKILL.md` 是 Codex 要求的固定入口文件名，不能改名；中文显示名仍为“RCA学生个人介绍信息离线归档”。

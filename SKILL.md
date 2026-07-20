---
name: archive-rca-profile
description: 为 2024 年 RCA 学生 Profile 页面创建忠实、完整、可离线浏览的本地归档；当用户要求克隆、复制、保存、下载或归档 2024.rca.ac.uk 下包含 `/profile/` 的学生页面时使用。Create faithful, complete, offline archives of 2024 RCA student Profile pages; use when asked to clone, copy, save, download, or archive a student page under `/profile/` on 2024.rca.ac.uk, preserving the original layout, fonts, icons, photos, project images, carousels, lightboxes, and responsive behavior.
---

# RCA 学生 Profile 忠实离线归档 / Faithful RCA Student Profile Archive

创建忠实的离线副本，不要重新设计页面或用近似排版代替官网结构。
Create a faithful offline copy. Do not redesign the page or replace the original structure with an approximation.

## 操作流程 / Workflow

1. 确认 URL 属于 `2024.rca.ac.uk` 且路径包含 `/profile/`。
   Confirm that the URL belongs to `2024.rca.ac.uk` and contains `/profile/`.
2. 在可写工作区选择临时目录。除非用户另有指定，将输出文件夹命名为 `<profile-slug>-rca-profile`。
   Choose a staging directory in a writable workspace. Unless specified otherwise, name the output folder `<profile-slug>-rca-profile`.
3. 运行以下命令，并相对于本文件解析脚本路径：
   Run the following command, resolving the script path relative to this file:

   ```bash
   python3 scripts/archive_rca_profile.py '<profile-url>' --output '<staging-directory>'
   ```

4. 阅读归档摘要。核心资源下载失败或 Profile 图片仍指向远程地址时，先重试并补齐资源。
   Read the archive summary. If a core asset failed or any Profile image still points to a remote URL, retry and complete the archive before continuing.
5. 使用 `python3 -m http.server <unused-port>` 启动临时服务器。端口绑定受限时申请批准后重试。
   Start a temporary server with `python3 -m http.server <unused-port>`. If port binding is restricted, request approval and retry.
6. 使用 Browser skill，以相同视口对比本地归档和官网，至少检查页头与导航、姓名与专业、联系方式与外链图标、个人照片、首个项目、About、轮播和灯箱；有多张图片时再检查一个轮播页面，必要时检查移动端。
   Use the Browser skill to compare the local archive with the live page at the same viewport. Check the header and navigation, name and programme, contact and external-link icons, portrait, first project, About section, carousel, and lightbox. Check another slide when multiple images exist and test mobile when relevant.
7. 验证 DOM 中的姓名、项目数量、About 内容和本地化图片；检查浏览器日志和服务器请求，确保核心资源无缺失。缺少 favicon 不影响完成。
   Verify the name, project count, About content, and localized images in the DOM. Check browser logs and server requests for missing core assets. A missing favicon is non-blocking.
8. 将完成的文件夹移动到用户指定位置。同名文件夹已存在时先备份，不要静默覆盖。
   Move the completed folder to the user's chosen location. Back up an existing folder with the same name; never overwrite it silently.
9. 需要分享时，压缩完整文件夹而非单独发送 `index.html`。使用标准 ZIP，确保 ZIP 内只有一个完整的顶层归档文件夹。macOS 或 Linux 可运行：
   When sharing, compress the complete folder rather than sending `index.html` alone. Use a standard ZIP containing one complete top-level archive folder. On macOS or Linux, run:

   ```bash
   zip -r -X '<profile-slug>-rca-profile.zip' '<profile-slug>-rca-profile'
   ```

10. 把 ZIP 解压到全新的临时目录，从解压后的文件夹打开 `index.html` 做最终验收。不要把 ZIP 内部预览当作有效测试。
    Extract the ZIP into a fresh temporary directory and open `index.html` from the extracted folder for final validation. Opening it inside a ZIP preview is not a valid test.
11. 返回 `index.html`、文件夹及 ZIP（如有）的链接，说明项目数量和高清灯箱原图情况，并提醒收件人先完整解压。
    Return links to `index.html`, the folder, and the ZIP when created. Report the project and full-resolution lightbox counts, and remind the recipient to extract the ZIP completely.

## 忠实还原规则 / Fidelity Rules

- 使用官网原始 HTML、主题 CSS、Source Sans、Dashicons、jQuery、RCA 主题 JavaScript、Splide 和 Parvus。
  Use the original HTML, theme CSS, Source Sans, Dashicons, jQuery, RCA theme JavaScript, Splide, and Parvus.
- 将所有项目展示图和高清灯箱原图保存到本地。
  Save every project display image and full-resolution lightbox image locally.
- 移除统计分析、标签管理器和 Cookie 同意服务；保留普通导航和社交媒体外链。
  Remove analytics, tag managers, and cookie-consent services; preserve ordinary navigation and social links.
- 将 jQuery 保留在 `<head>`，因为 RCA 内联脚本会提前使用它。
  Keep jQuery in `<head>` because RCA inline scripts use it before the document ends.
- 除非原页面无法获取且用户明确接受近似版本，否则禁止自定义重排。
  Do not substitute a custom layout unless the original page is unavailable and the user explicitly accepts an approximation.
- 必须视觉对比，不能只根据文字提取结果宣布完成。
  Require visual comparison; never declare completion from extracted text alone.

## Windows 与 macOS 兼容 / Windows and macOS Compatibility

- 使用相对路径和正斜杠，如 `assets/css/theme.min.css`。禁止 `file:///Users/...`、`C:\...`、反斜杠资源路径或其他机器专属绝对路径。
  Use relative paths with forward slashes, such as `assets/css/theme.min.css`. Forbid `file:///Users/...`, `C:\...`, backslash asset paths, and machine-specific absolute paths.
- 不使用符号链接；字体、样式、脚本和图片必须是归档中的普通文件。
  Do not use symlinks. Fonts, styles, scripts, and images must be ordinary files inside the archive.
- HTML、JSON 和说明使用 UTF-8；自动生成的资源名尽量使用 ASCII 安全字符。
  Encode HTML, JSON, and instructions as UTF-8; prefer ASCII-safe generated asset names.
- 始终一起移动、压缩、解压和备份 `index.html` 与 `assets`。
  Always move, compress, extract, and back up `index.html` together with `assets`.
- Windows：右键 ZIP，选择“全部解压 / Extract All”，进入解压后的文件夹再打开 `index.html`；地址栏不应包含 `.zip` 或 `AppData/Local/Temp`。
  Windows: right-click the ZIP, choose Extract All, enter the extracted folder, and open `index.html`; the address bar must not contain `.zip` or `AppData/Local/Temp`.
- macOS：双击 ZIP 完成解压，再从新生成的文件夹打开 `index.html`。
  macOS: double-click the ZIP to extract it, then open `index.html` from the new folder.
- 解压后通常可直接浏览。如本地脚本受限，在解压目录运行 `python -m http.server 8000`（Windows）或 `python3 -m http.server 8000`（macOS），再访问 `http://localhost:8000/`。
  Direct browsing normally works after extraction. If local scripts are restricted, run `python -m http.server 8000` on Windows or `python3 -m http.server 8000` on macOS, then visit `http://localhost:8000/`.
- 必须在全新解压副本上验收最终 ZIP，并检查其内容结构和相对路径。
  Validate the final ZIP from a freshly extracted copy and inspect its contents and relative paths.

## 故障恢复 / Troubleshooting

- 遇到 `Connection reset by peer` 时重新运行脚本；脚本会跳过已完整下载的文件。
  Rerun after `Connection reset by peer`; the script skips files already downloaded completely.
- 图片尺寸变体失败时，下载高清原图并同时用于展示和灯箱。
  If a WordPress image variant fails, use the full-resolution original for display and lightbox.
- 外链图标缺失时检查 `dashicons.min.css` 和 `<head>` 中的 jQuery。
  If external-link icons are missing, check `dashicons.min.css` and jQuery in `<head>`.
- 轮播失效时检查 `theme.js`、`splide.min.js` 和 `parvus.min.js` 是否在 HTML 内容之后加载。
  If the carousel fails, verify that `theme.js`, `splide.min.js`, and `parvus.min.js` load after the HTML content.
- 页面变成无样式长菜单并出现破损图片时，先检查地址栏。包含 `.zip`、`AppData/Local/Temp` 或压缩包名称，表示网页在 ZIP 内部打开；要求先全部解压。
  If the page becomes an unstyled menu with broken images, check the address bar. `.zip`, `AppData/Local/Temp`, or the archive name means the page was opened inside the ZIP; extract it completely first.
- 解压后仍无样式时，确认 `index.html` 同级有 `assets`，并排除 macOS 绝对路径、Windows 盘符和反斜杠资源路径。
  If the extracted page is still unstyled, confirm that `assets` sits beside `index.html` and eliminate macOS absolute paths, Windows drive paths, and backslash asset paths.

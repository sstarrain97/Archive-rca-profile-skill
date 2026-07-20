---
name: archive-rca-profile
description: 为 2024 年 RCA 学生 Profile 页面创建忠实、完整、可离线浏览的本地归档。当用户要求克隆、复制、保存、下载或归档 2024.rca.ac.uk 下包含 `/profile/` 的学生页面时使用；尤其适用于需要保留官网排版、字体、图标、个人照片、项目图片、轮播、灯箱和响应式效果，并在原网站下线后继续访问的任务。
---

# RCA 学生主页忠实离线归档

创建忠实的离线副本，不要重新设计页面，也不要用近似排版代替官网结构。

## 操作流程

1. 确认用户提供的 URL 属于 `2024.rca.ac.uk`，并且路径中包含 `/profile/`。
2. 在具有写入权限的工作区内选择临时目录。除非用户指定其他名称，否则将输出文件夹命名为 `<profile-slug>-rca-profile`。
3. 运行：

   ```bash
   python3 scripts/archive_rca_profile.py '<profile-url>' --output '<staging-directory>'
   ```

   相对于本 `SKILL.md` 文件解析 `scripts/archive_rca_profile.py` 的真实路径。如果沙盒限制网络访问，在获得所需批准后重试同一命令。
4. 阅读脚本输出的归档摘要。任何核心资源下载失败，或仍有 Profile 图片指向远程地址，都应视为失败。先重试并补齐资源，再继续操作。
5. 使用 `python3 -m http.server <未占用端口>` 启动临时本地服务器。如果本地端口绑定受到限制，申请批准后启动。
6. 在 Browser skill 可用时使用它。以相同浏览器视口分别打开本地归档和原始官网，至少对比以下内容：
   - RCA 页头、菜单与搜索栏、面包屑导航
   - 姓名、专业、联系方式、外部链接图标和个人照片
   - 第一张项目图片、说明文字、轮播控制和 About 栏
   - 页面存在多张图片时，再检查至少一个其他轮播页面
   - 当响应式还原很重要时，再检查移动端视口
7. 确认本地 DOM 中包含正确姓名、全部项目页面、About 内容，以及已经本地化的个人照片和项目图片。检查浏览器日志和本地服务器请求，确保核心资源没有缺失。缺少 favicon 不影响归档完成。
8. 将完成的文件夹移动到用户指定的归档位置。如果用户本轮没有指定、但上下文中已有明确位置，则继续使用该位置；否则询问用户。目标位置已存在同名文件夹时，先备份旧文件夹，不要静默覆盖。
9. 如果需要发送给他人，压缩完整的 `<profile-slug>-rca-profile` 文件夹，而不是单独压缩或发送 `index.html`。使用标准 ZIP，并保证 ZIP 内只有一个完整的顶层归档文件夹。macOS 或 Linux 可使用：

   ```bash
   zip -r -X '<profile-slug>-rca-profile.zip' '<profile-slug>-rca-profile'
   ```

10. 将 ZIP 解压到一个全新的临时目录，再从已解压的文件夹中打开 `index.html` 做最终验收。不要把在 ZIP 预览器或压缩文件夹内部打开网页视为有效测试。
11. 返回本地 `index.html`、文件夹和（如已创建）ZIP 的可点击链接，并说明归档了多少个项目、是否包含高清灯箱原图。明确提醒收件人：必须先完整解压 ZIP，才能打开 `index.html`。

## 忠实还原规则

- 使用官网原始 HTML、官方主题 CSS、Source Sans 字体、Dashicons、jQuery、RCA 主题 JavaScript、Splide 和 Parvus。
- 将项目展示图片及其高清灯箱原图全部保存到本地。
- 移除统计分析、标签管理器和 Cookie 同意服务；这些服务不适合离线归档，也会遮挡对比截图。
- 保留普通的官网导航链接和社交媒体外链。
- 将 jQuery 保留在文档 `<head>` 中，因为 RCA 的内联脚本会在页面底部之前使用它。
- 除非无法获取原始页面，并且用户明确接受近似版本，否则禁止用自定义 HTML/CSS 重新排版。
- 不能只根据文字提取结果宣布完成；必须进行视觉对比。

## Windows 与 macOS 兼容规则

- 所有本地资源必须使用相对路径和正斜杠，例如 `assets/css/theme.min.css`。禁止写入 `file:///Users/...`、`C:\...`、反斜杠资源路径或其他只在一台电脑上有效的绝对路径。
- 不要使用符号链接。字体、样式、脚本和图片必须是归档文件夹内的普通文件。
- HTML、JSON 和说明文件使用 UTF-8 编码；自动生成的资源文件名尽量使用 ASCII 安全字符。
- `index.html` 与整个 `assets` 文件夹必须始终一起移动、压缩、解压和备份，不能只发送 HTML 文件。
- Windows 收件人必须先右键 ZIP，选择“全部解压/Extract All”，再进入解压后的文件夹双击 `index.html`。地址栏中不应出现 `.zip` 或 `AppData/Local/Temp`。
- macOS 收件人必须先双击 ZIP 完成解压，再进入新生成的文件夹打开 `index.html`。
- 正常情况下，解压后可直接以 `file://` 方式浏览。如浏览器对本地脚本有额外限制，可在解压后的目录运行 `python -m http.server 8000`（Windows）或 `python3 -m http.server 8000`（macOS），然后访问 `http://localhost:8000/`。
- 最终 ZIP 的验收必须在一个全新解压副本上进行，并至少使用 Windows Edge/Chrome 的等效行为检查一次资源是否完整。无法实际使用 Windows 时，要检查 ZIP 内容结构和相对资源路径，并把 Windows 解压步骤写入交付说明。

## 故障恢复

- 遇到 `Connection reset by peer` 时重新运行脚本。脚本会跳过已完整下载的文件，只补齐失败资源。
- 某个 WordPress 图片尺寸变体无法下载时，下载高清原图，并将其同时用于页面展示和灯箱。
- 外部链接图标缺失时，确认 `dashicons.min.css` 已经本地化，并确认 jQuery 在 `<head>` 中加载。
- 轮播控制失效时，确认 `theme.js`、`splide.min.js` 和 `parvus.min.js` 在 HTML 内容之后加载。
- 如果页面呈现为无样式的长菜单、RCA 标志或图片破损，先查看浏览器地址栏。若路径中包含 `.zip`、`AppData/Local/Temp` 或压缩包名称，说明用户正在 ZIP 内部打开 `index.html`；要求先“全部解压”，这不是 Windows 与网页代码不兼容。
- 如果解压后仍然无样式，确认 `index.html` 同级存在 `assets` 文件夹，并检查 HTML 中不存在 macOS 绝对路径、Windows 盘符路径或反斜杠资源路径。

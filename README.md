# 元环智能公众号排版 Skill

把 Markdown、Word、PDF 或纯文本排成微信公众号文章。使用「元环紫绿」主题，提供带紫色章节编号、淡紫笔触和可编辑预览的内联 HTML。

## 安装与使用

需要 Git 和 Python 3。把技能安装到 Codex 的个人技能目录。

```bash
git clone https://github.com/Ashleytt11/yuanhuan-gzh.git ~/.codex/skills/yuanhuan-gzh
```

在 Codex 中说「用 yuanhuan-gzh 给这份 Word 稿排版成公众号文章」。技能会整理原稿、按主题生成正文 HTML 和可编辑预览，并运行格式校验。给其他公众号排版时，在接稿时提供自己的署名和尾栏文案。

打开预览后，可以直接修改段落、加粗、加淡紫笔触或插图。点「复制排版到公众号」获取富文本。复制时，淡紫笔触会转成选中文字的淡紫高亮，图片会转成编号标记，供你在公众号编辑器里上传并替换。也可以点「保存修改」下载 HTML 后继续编辑。

主题配置在 `references/theme-index.md`；组件和使用规则在 `references/theme-yuanhuan-violet-lime.md`。如需微调颜色或组件，修改主题文件后执行：

```bash
python3 scripts/component_lint.py .
```

## 来源与许可

本项目基于甲木与摸鱼小李的 [gzh-design-skill](https://github.com/isjiamu/gzh-design-skill) 修改。2026 年 12 月 2 日公开版本包含元环紫绿排版组件、编辑预览与富文本复制适配。延续 [GNU AGPL-3.0-or-later](LICENSE) 许可。

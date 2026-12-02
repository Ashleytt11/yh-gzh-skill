#!/usr/bin/env python3
"""把已校验的公众号正文片段（纯 <section>）包成可编辑的浏览器预览页。

用户打开预览页 → 可直接修改正文和标题，选中文字切换加粗/淡紫笔触，或点击段落后添加图片 → 复制富文本到公众号，
或下载修改后的纯正文 HTML。复制保留文章内联样式，图片则转换为编号插图标记，
以便在公众号编辑器中按顺序上传平台素材。

工具栏和 JS 只存在于预览外壳里，**不在被复制的 section 内**，所以粘进公众号的
仍是干净合规的正文，不含 <script>/<button>。校验请对原始 section 文件跑
validate_gzh_html.py（本预览页含 script/style，不参与校验）。

用法:
    wrap_preview.py <section.html> [output.html]
    默认输出 <section去扩展名>_预览.html
"""

import os
import sys


def main():
    if len(sys.argv) < 2:
        print("用法: wrap_preview.py <section.html> [output.html]")
        sys.exit(1)
    src = sys.argv[1]
    if not os.path.isfile(src):
        print(f"✗ 找不到文件: {src}")
        sys.exit(1)

    content = open(src, encoding="utf-8").read().strip()
    tpl_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "..", "assets", "preview-template.html")
    tpl = open(tpl_path, encoding="utf-8").read()

    title = os.path.splitext(os.path.basename(src))[0]
    out_html = tpl.replace("{{TITLE}}", title).replace("<!--GZH_CONTENT-->", content)

    out = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(src)[0] + "_预览.html"
    open(out, "w", encoding="utf-8").write(out_html)
    print(f"✓ 已生成可编辑正文、加粗、淡紫笔触和添加图片的预览页: {out}")
    print("  点击文字直接修改；保存后可重新导入继续编辑；复制到公众号后按编号上传图片。")


if __name__ == "__main__":
    main()

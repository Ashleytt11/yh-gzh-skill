#!/usr/bin/env python3
"""Collect exactly the images referenced by a finished article HTML, in order."""

import argparse
import base64
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlparse


class ImageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "img":
            attributes = dict(attrs)
            self.images.append((attributes.get("src", ""), attributes.get("alt", "")))


def extension_for(data):
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return ".png"
    if data.startswith(b"\xff\xd8\xff"):
        return ".jpg"
    if data.startswith((b"GIF87a", b"GIF89a")):
        return ".gif"
    if data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        return ".webp"
    raise ValueError("图片格式不受支持；请使用 PNG、JPG、GIF 或 WebP")


def image_bytes(src, html_dir):
    if src.startswith("data:"):
        match = re.fullmatch(r"data:image/(?:png|jpeg|jpg|gif|webp);base64,(.*)", src, re.I | re.S)
        if not match:
            raise ValueError("遇到无法解码的嵌入图片")
        return base64.b64decode(match.group(1), validate=True)
    parsed = urlparse(src)
    if parsed.scheme not in ("", "file"):
        raise ValueError(f"远程图片需先单独下载为本地文件：{src}")
    path = Path(unquote(parsed.path))
    if not path.is_absolute():
        path = html_dir / path
    return path.read_bytes()


def safe_name(alt):
    # The first phrase is enough for a useful upload filename, including
    # the long bilingual brand-footer alt text.
    label = alt.split("，", 1)[0].strip()
    label = re.sub(r"[^\w\u4e00-\u9fff]+", "-", label, flags=re.UNICODE).strip("-_ ")
    return label[:30].rstrip("-_ ") or "文章图片"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path, help="最终公众号正文 HTML")
    parser.add_argument("output_dir", type=Path, help="新的独立上传图片文件夹")
    args = parser.parse_args()
    article = args.html.resolve()
    output = args.output_dir.resolve()
    if output.exists() and any(output.iterdir()):
        parser.error(f"输出文件夹不为空，请指定一个新的文件夹：{output}")

    image_parser = ImageParser()
    image_parser.feed(article.read_text(encoding="utf-8"))
    if not image_parser.images:
        parser.error("文章 HTML 中没有找到图片")

    ready = []
    for number, (src, alt) in enumerate(image_parser.images, 1):
        if not src:
            parser.error(f"第 {number} 张图片没有 src")
        data = image_bytes(src, article.parent)
        ext = extension_for(data)
        ready.append((f"{number:02d}-{safe_name(alt)}{ext}", data))

    output.mkdir(parents=True, exist_ok=True)
    for name, data in ready:
        (output / name).write_bytes(data)
        print(name)
    print(f"共 {len(ready)} 张图片：{output}")


if __name__ == "__main__":
    main()

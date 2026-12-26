"""在手工给定的格式清单中查找匹配项，行号从 1 开始。"""

import json
import sys


FORMATS = {"PNG", "JPG", "JPEG", "WEBP", "GIF", "BMP", "SVG", "TIF", "TIFF", "AVIF", "HEIC", "HEIF"}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError
        result[key] = value
    return result


def reject_constant(_):
    raise ValueError


def normalize(value):
    if type(value) is not str or not value.isascii() or value.upper() not in FORMATS:
        raise ValueError
    return value.upper()


def main():
    try:
        data = json.loads(
            sys.stdin.buffer.read().decode("utf-8"),
            object_pairs_hook=unique_object,
            parse_constant=reject_constant,
        )
        if type(data) is not dict or data.keys() != {"format", "items"}:
            raise ValueError
        target = normalize(data["format"])
        if type(data["items"]) is not list:
            raise ValueError
        rows = [
            str(index)
            for index, item in enumerate(data["items"], start=1)
            if normalize(item) == target
        ]
    except (ValueError, RecursionError, OSError):
        print("输入无效。请仅提供目标格式 format 和格式清单 items，并使用支持的格式名。")
        return 1
    print(f"匹配行号为 {'、'.join(rows)}，共 {len(rows)} 项。" if rows else "无匹配行，共 0 项。")
    return 0


if __name__ == "__main__":
    sys.exit(main())

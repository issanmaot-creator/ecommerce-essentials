"""从标准输入读取一组像素尺寸，输出约分后的宽高比。"""

import json
import math
import sys


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError
        result[key] = value
    return result


def reject_constant(_):
    raise ValueError


def main():
    try:
        data = json.loads(
            sys.stdin.buffer.read().decode("utf-8"),
            object_pairs_hook=unique_object,
            parse_constant=reject_constant,
        )
        if type(data) is not dict or data.keys() != {"width", "height"}:
            raise ValueError
        width, height = data["width"], data["height"]
        if any(type(n) is not int or n <= 0 for n in (width, height)):
            raise ValueError
        divisor = math.gcd(width, height)
        result = f"宽高比为 {width // divisor}:{height // divisor}。"
    except (ValueError, RecursionError, OSError):
        print("输入无效。请仅提供宽度和高度两个正整数，字段名分别为 width 和 height。")
        return 1
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())

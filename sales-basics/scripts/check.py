"""从标准输入读取两期总额，输出差额和变化率。"""

import json
import sys
from decimal import Decimal, ROUND_HALF_UP, localcontext


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError
    return result


def amount(value):
    if not isinstance(value, Decimal) or not value.is_finite() or value < 0:
        raise ValueError
    if value == 0:
        return Decimal(0)
    # 限制展开后的长度，避免短指数写法产生超长输出。
    if value.adjusted() >= 100 or value.as_tuple().exponent < -100:
        raise ValueError
    return value


def compare(data):
    if not isinstance(data, dict) or set(data) != {"previous", "current"}:
        raise ValueError
    before = amount(data["previous"])
    after = amount(data["current"])
    with localcontext() as context:
        context.prec = 410
        context.rounding = ROUND_HALF_UP
        difference = after - before
        change = format(difference.normalize(), "+f") if difference else "0"
        if not before:
            rate = "不计算（上期为 0）"
        else:
            percent = (difference * 100 / before).quantize(Decimal("0.01"))
            rate = f"{percent:+.2f}%" if percent else "0.00%"
    return f"差额：{change}\n变化率：{rate}"


def main():
    try:
        data = json.loads(
            sys.stdin.buffer.read().decode("utf-8"),
            object_pairs_hook=unique_object,
            parse_int=Decimal,
            parse_float=Decimal,
        )
        print(compare(data))
    except (ValueError, ArithmeticError, RecursionError):
        print("输入无效。请只提供上期和本期两个非负总额，字段名分别为 previous 和 current。")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

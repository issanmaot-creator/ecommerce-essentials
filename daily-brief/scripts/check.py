"""从标准输入读取一份任务状态列表，生成晨会摘要。"""

import json
import sys
from collections import Counter


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError
    return result


def summarize(data):
    if not isinstance(data, dict) or set(data) != {"tasks"}:
        raise ValueError
    tasks = data["tasks"]
    if not isinstance(tasks, list) or any(
        status not in ("完成", "进行中", "待办") for status in tasks
    ):
        raise ValueError

    counts = Counter(tasks)
    done, active, todo = counts["完成"], counts["进行中"], counts["待办"]
    if not tasks:
        note = "本次清单为空。"
    elif active + todo == 0:
        note = "清单中的任务已全部完成。"
    else:
        note = f"还有 {active + todo} 项任务未完成。"
    return (
        f"共 {len(tasks)} 项，完成 {done} 项，进行中 {active} 项，待办 {todo} 项。\n"
        f"晨会摘要：{note}"
    )


def main():
    try:
        data = json.loads(
            sys.stdin.buffer.read().decode("utf-8"),
            object_pairs_hook=unique_object,
        )
        print(summarize(data))
    except (ValueError, RecursionError):
        print("输入无效。请只提供 tasks 数组，每项须为“完成”“进行中”或“待办”。")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

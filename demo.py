"""用随包虚构输入运行四个示例。Python 3.9+，仅用标准库。"""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
TOOLS = (
    ("sales-basics", "两期销售额"),
    ("photo-basics", "图片宽高比"),
    ("daily-brief", "晨会任务简报"),
    ("asset-filter", "图片格式筛选"),
)


def main():
    for index, (folder, title) in enumerate(TOOLS, 1):
        try:
            tool = ROOT / folder
            result = subprocess.run(
                [sys.executable, "-I", "-B", "-X", "utf8", str(tool / "scripts/check.py")],
                input=(tool / "example.json").read_bytes(),
                capture_output=True,
                timeout=10,
            )
        except (OSError, subprocess.TimeoutExpired):
            print(f"{folder} 运行失败。请检查脚本和示例文件。", file=sys.stderr)
            return 1
        if result.returncode:
            print(f"{folder} 未通过输入检查，请核对 example.json。", file=sys.stderr)
            return 1
        print(f"[{index}/4] {title}")
        print(result.stdout.decode("utf-8").strip())
        if index < len(TOOLS):
            print()
    return 0


if __name__ == "__main__":
    sys.exit(main())

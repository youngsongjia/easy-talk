"""Check visible plain text on stdin without storing or echoing the answer."""
import argparse
from pathlib import Path
import re
import sys


def positive(value):
    if not re.fullmatch(r"[1-9][0-9]*", value):
        raise argparse.ArgumentTypeError("字数上限必须是正整数")
    return int(value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=positive, help="本次上限，默认读取技能配置")
    limit = parser.parse_args().limit
    if limit is None:
        skill = Path(__file__).resolve().parents[1] / "SKILL.md"
        header = skill.read_text(encoding="utf-8").split("---", 2)[1]
        match = re.search(r'^  default_chars: "([1-9][0-9]*)"$', header, re.M)
        if not match:
            parser.error("请核对 SKILL.md 中的 default_chars")
        limit = int(match[1])
    count = sum(not char.isspace() for line in sys.stdin for char in line)
    if count == 0:
        parser.error("没有可计数的正文")
    print(f"{count}/{limit} 字，" + ("通过" if count <= limit else f"超出 {count-limit} 字，请重写"))
    return int(count > limit)


if __name__ == "__main__":
    sys.exit(main())

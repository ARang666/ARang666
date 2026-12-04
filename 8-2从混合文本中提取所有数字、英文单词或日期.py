# 8-2.py  任务 2：从混合文本中提取数字、英文单词、日期
import re
from datetime import date

FILE = r"C:\Users\32763\Downloads\02_混合文本.txt"

NUMBER = re.compile(r"[0-9]+(?:\.[0-9]+)?")                 # 整数或小数
WORD = re.compile(r"[A-Za-z]+(?:[-'][A-Za-z]+)*")           # 英文单词，兼容 ACM-ICPC
DATE = re.compile(
    r"(?P<y>[0-9]{4})\s*[-/.年]\s*"
    r"(?P<m>[0-9]{1,2})\s*[-/.月]\s*"
    r"(?P<d>[0-9]{1,2})\s*日?"
)

def main():
    text = open(FILE, encoding="utf-8").read()

    numbers = NUMBER.findall(text)
    words = WORD.findall(text)

    print(f"数字（{len(numbers)} 个）：")
    print("  " + " ".join(numbers))

    print(f"\n英文单词（{len(words)} 个）：")
    print("  " + " ".join(words))

    print("\n日期：")
    for m in DATE.finditer(text):
        raw = m.group(0)
        try:
            iso = date(int(m["y"]), int(m["m"]), int(m["d"])).isoformat()
        except ValueError:
            print(f"  {raw:<16}→ 非法日期")
            continue
        flag = "" if raw == iso else "   ← 归一化"
        print(f"  {raw:<16}→ {iso}{flag}")

if __name__ == "__main__":
    main()
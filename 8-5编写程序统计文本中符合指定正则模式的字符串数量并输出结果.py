# 8-5.py  任务 5：统计文本中符合指定正则模式的字符串数量
import re
from collections import Counter

BASE = r"C:\Users\32763\Downloads"
FILES = {
    "02_混合文本": "02_混合文本.txt",
    "03_违规留言": "03_违规留言.txt",
    "04_访问日志": "04_访问日志.txt",
    "05_课程评论": "05_课程评论.txt",
}

# 注意 (?<![0-9]) 和 (?![0-9]) 这两个数字边界：
# 不加的话，身份证号 110105199803075214 中间会被截出 “19980307521” 当手机号。
PATTERNS = {
    "手机号": re.compile(r"(?<![0-9])1[3-9][0-9]{9}(?![0-9])"),
    "邮箱": re.compile(
        r"[A-Za-z0-9_%+\-]+(?:\.[A-Za-z0-9_%+\-]+)*"
        r"@(?:[A-Za-z0-9\-]+\.)+[A-Za-z]{2,}"
    ),
    "身份证号": re.compile(
        r"(?<![0-9X])[1-9][0-9]{5}[0-9]{4}"
        r"(?:0[1-9]|1[0-2])(?:0[1-9]|[12][0-9]|3[01])"
        r"[0-9]{3}[0-9X](?![0-9X])"
    ),
    "日期": re.compile(r"[0-9]{4}[-/.年][0-9]{1,2}[-/.月][0-9]{1,2}日?"),
    "URL": re.compile(r"https?://[^\s，。；、）】]+"),
}

def main():
    texts = {
        name: open(f"{BASE}\\{fn}", encoding="utf-8-sig").read()
        for name, fn in FILES.items()
    }

    print(f'{"模式":<8}' + "".join(f"{n:<16}" for n in FILES))
    print("-" * 72)
    for label, pattern in PATTERNS.items():
        line = f"{label:<8}"
        for name in FILES:
            line += f"{len(pattern.findall(texts[name])):<16}"
        print(line)

    # 附加：访问次数前 3 的 IP（05_课程评论 第 15 行的题目）
    ips = Counter(re.findall(r"(?:[0-9]{1,3}\.){3}[0-9]{1,3}",
                             texts["04_访问日志"]))
    print("\n访问次数前 3 的 IP：")
    for ip, n in ips.most_common(3):
        print(f"  {ip:<16}{n} 次")

if __name__ == "__main__":
    main()
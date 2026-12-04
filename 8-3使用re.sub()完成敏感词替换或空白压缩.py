# 8-3.py  任务 3：用 re.sub() 做敏感词替换 + 空白压缩
import re

FILE = r"C:\Users\32763\Downloads\03_违规留言.txt"

SENSITIVE = ["广告", "代考", "代写", "刷单", "兼职",
             "免费领取", "加微信", "点击链接", "日结", "面议", "优惠券"]
RE_SENSITIVE = re.compile("|".join(map(re.escape, SENSITIVE)))

# 顺手把联系方式一起打码：手机号 / 邮箱 / URL / QQ 或微信号
RE_CONTACT = re.compile(
    r"1[3-9][0-9]{9}"
    r"|[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}"
    r"|https?://\S+"
    r"|(?:QQ|微信)\s*[:：]?\s*[A-Za-z0-9_]{4,}",
    re.IGNORECASE,
)

def mask(m):
    """用等长的＊替换，保持排版大致不变。"""
    return "＊" * len(m.group(0))

def main():
    text = open(FILE, encoding="utf-8").read()

    hits = RE_SENSITIVE.findall(text)
    print(f"命中敏感词 {len(hits)} 处：{hits}\n")

    # 顺序很重要：先打码联系方式，再打码敏感词。
    # 反过来的话“加微信 abc12345”里的“微信”会先变成＊，abc12345 就漏网了。
    text = RE_CONTACT.sub(mask, text)
    text = RE_SENSITIVE.sub(mask, text)

    # 只压缩行内空白。用 [ \t\u3000\xa0]+ 而不是 \s+，
    # 因为 \s 会把换行也吃掉，整个文件会挤成一行。
    lines = [re.sub(r"[ \t\u3000\xa0]+", " ", ln).strip()
             for ln in text.splitlines()]
    lines = [ln for ln in lines if ln]

    print(f"清洗后 {len(lines)} 行：")
    for i, ln in enumerate(lines, 1):
        print(f"{i:>2}. {ln}")

if __name__ == "__main__":
    main()
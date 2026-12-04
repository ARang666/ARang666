# 8-1.py  任务 1：用正则验证手机号、邮箱、身份证号
import csv
import re
from datetime import date

FILE = r"C:\Users\32763\Downloads\01_待验证清单.csv"

# 手机号：1 开头 → 第二位 3~9 → 再跟 9 位数字
# 必须写 [0-9] 而不是 \d：\d 会匹配全角“８”，导致 1381234567８ 被误判为合法
PHONE = r"1[3-9][0-9]{9}"

# 邮箱：本地部分用点分段但不能以点开头/结尾/连续；顶级域名至少 2 个字母
EMAIL = (
    r"[A-Za-z0-9_%+\-]+(?:\.[A-Za-z0-9_%+\-]+)*"
    r"@(?:[A-Za-z0-9](?:[A-Za-z0-9\-]{0,61}[A-Za-z0-9])?\.)+[A-Za-z]{2,}"
)

# 身份证：6 位地区码 + 8 位生日 + 3 位顺序码 + 1 位校验位
IDCARD = (
    r"[1-9][0-9]{5}"
    r"[0-9]{4}(?:0[1-9]|1[0-2])(?:0[1-9]|[12][0-9]|3[01])"
    r"[0-9]{3}[0-9X]"
)

def check_phone(value):
    return re.fullmatch(PHONE, value) is not None

def check_email(value):
    return re.fullmatch(EMAIL, value) is not None

def check_idcard(value):
    if re.fullmatch(IDCARD, value) is None:
        return False
    # 正则挡不住“2 月 30 日”这种，交给 date 再判一次
    try:
        date(int(value[6:10]), int(value[10:12]), int(value[12:14]))
    except ValueError:
        return False
    return True

CHECKERS = {"手机号": check_phone, "邮箱": check_email, "身份证号": check_idcard}

def main():
    with open(FILE, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    good = bad = 0
    for row in rows:
        kind, value = row["类型"], row["取值"]
        ok = CHECKERS[kind](value)
        good += ok
        bad += not ok
        print(f'{row["序号"]:>2}  {kind:<4}  {value:<26} {"通过" if ok else "不通过"}')

    print(f"\n合计：通过 {good} 条，拦截 {bad} 条")

if __name__ == "__main__":
    main()
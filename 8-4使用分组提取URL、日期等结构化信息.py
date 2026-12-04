# 8-4.py  任务 4：用分组提取 URL、日期等结构化信息
import re

FILE = r"C:\Users\32763\Downloads\04_访问日志.txt"

# 一行日志：日期 时间 IP 方法 URL 状态码 耗时
LOG = re.compile(
    r"^(?P<date>[0-9]{4}-[0-9]{2}-[0-9]{2})\s+"
    r"(?P<time>[0-9]{2}:[0-9]{2}:[0-9]{2})\s+"
    r"(?P<ip>(?:[0-9]{1,3}\.){3}[0-9]{1,3})\s+"
    r"(?P<method>[A-Z]+)\s+"
    r"(?P<url>\S+)\s+"
    r"(?P<status>[0-9]{3})\s+"
    r"(?P<elapsed>[0-9]+(?:\.[0-9]+)?)$"
)

# URL：协议 / 主机 / 端口 / 路径 / 查询串
URL = re.compile(
    r"^(?P<scheme>https?)://"
    r"(?P<host>[^/:?#]+)"
    r"(?::(?P<port>[0-9]+))?"
    r"(?P<path>[^?#]*)"
    r"(?:\?(?P<query>[^#]*))?$"
)

def main():
    rows = []
    for line in open(FILE, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        m = LOG.match(line)
        if not m:
            print("解析失败：", line)
            continue
        rec = m.groupdict()
        u = URL.match(rec["url"])
        if u:
            rec.update(u.groupdict())
        rows.append(rec)

    print(f"共解析 {len(rows)} 行\n")
    print(f'{"时间":<10}{"IP":<16}{"方法":<7}{"主机":<24}{"状态":<6}耗时')
    print("-" * 68)
    for r in rows:
        print(f'{r["time"]:<10}{r["ip"]:<16}{r["method"]:<7}'
              f'{r.get("host", ""):<24}{r["status"]:<6}{r["elapsed"]}s')

    print("\n单条 URL 的分组拆解：")
    rec = next(r for r in rows if r.get("query"))
    print("  " + rec["url"])
    for key, value in URL.match(rec["url"]).groupdict().items():
        print(f"    {key:<7}= {value}")

if __name__ == "__main__":
    main()
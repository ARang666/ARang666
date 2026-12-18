import csv

def csv_stat():
    # 写入测试成绩 csv
    data = [
        ["姓名", "语文", "数学", "英语"],
        ["张三", 85, 92, 78],
        ["李四", 59, 66, 80],
        ["王五", 90, 95, 88],
        ["赵六", 72, 45, 60]
    ]
    with open("score.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(data)

    # 读取、统计数学平均分，筛选数学≥90 的学生
    scores = []
    pass_stu = []
    with open("score.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            math = int(row["数学"])
            scores.append(math)
            if math >= 90:
                pass_stu.append(row["姓名"])
    avg = sum(scores) / len(scores)
    print(f"数学平均分：{avg:.2f}")
    print(f"数学90分及以上：{pass_stu}")

csv_stat()

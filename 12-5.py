import csv
import json

def score_analysis():
    file_name = "scores_all.csv"
    # 原始数据
    rows = [
        ["name", "chinese", "math", "english"],
        ["小明", 88, 55, 91],
        ["小红", 94, 89, 82],
        ["小刚", 54, 60, 48],
        ["小丽", 77, 93, 85]
    ]
    with open(file_name, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerows(rows)

    stats = {
        "chinese": [],
        "math": [],
        "english": [],
        "fail_list": []
    }
    with open(file_name, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            ch = int(r["chinese"])
            ma = int(r["math"])
            en = int(r["english"])
            stats["chinese"].append(ch)
            stats["math"].append(ma)
            stats["english"].append(en)
            if ch < 60 or ma < 60 or en < 60:
                stats["fail_list"].append(r["name"])

    result = {
        "chinese_avg": sum(stats["chinese"])/len(stats["chinese"]),
        "math_avg": sum(stats["math"])/len(stats["math"]),
        "english_avg": sum(stats["english"])/len(stats["english"]),
        "fail_student": stats["fail_list"]
    }
    print(result)
    # 统计结果写入 json
    with open("score_result.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

score_analysis()

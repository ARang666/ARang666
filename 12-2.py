import json

stu_list = [
    {"name": "张三", "age": 18, "score": 85},
    {"name": "李四", "age": 19, "score": 77}
]
# 保存
with open("student.json", "w", encoding="utf-8") as f:
    json.dump(stu_list, f, ensure_ascii=False, indent=2)

# 读取恢复为 Python 对象
with open("student.json", "r", encoding="utf-8") as f:
    obj = json.load(f)
print(type(obj))
print(obj)

with open("test.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
    line_count = len(lines)
    char_count = 0
    word_count = 0
    for line in lines:
        char_count += len(line)
        word_count += len(line.split())

print("任务2 统计结果：")
print(f"行数：{line_count}")
print(f"字符数（含换行）：{char_count}")
print(f"单词数：{word_count}")

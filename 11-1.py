# 写入
with open("test.txt", "w", encoding="utf-8") as f:
    f.write("Hello Python\n")
    f.write("文件操作练习\n")
    f.write("this is a simple text file\n")

# 读取输出
with open("test.txt", "r", encoding="utf-8") as f:
    content = f.read()
print("任务1 文件内容：")
print(content)

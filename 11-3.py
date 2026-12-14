text = input("任务3，请输入追加内容：")
with open("test.txt", "a", encoding="utf-8") as f:
    f.write(text + "\n")

# 查看追加后结果
with open("test.txt", "r", encoding="utf-8") as f:
    print("追加后文件：")
    print(f.read())

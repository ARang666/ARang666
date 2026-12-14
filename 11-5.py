# with 上下文管理器，缩进内操作文件，离开缩进区域自动关闭文件
# 不需要写 f.close()，发生异常也会自动关闭，更安全
with open("test.txt", "r", encoding="utf-8") as f:
    print("任务5 with演示：")
    print(f.readline())
# 到这里文件已经自动关闭
print("出了with块，文件已自动关闭")

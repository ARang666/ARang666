src_name = "test.txt"
dst_name = "copy_test.txt"

# 复制
with open(src_name, "r", encoding="utf-8") as f1:
    data = f1.read()
with open(dst_name, "w", encoding="utf-8") as f2:
    f2.write(data)

# 对比
with open(src_name, "r", encoding="utf-8") as f_src, open(dst_name, "r", encoding="utf-8") as f_dst:
    s1 = f_src.read()
    s2 = f_dst.read()

print("任务4 文件对比：")
if s1 == s2:
    print("✅ 内容相同")
else:
    print("❌ 内容不同")

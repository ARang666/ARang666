def copy_bin_file(src_path, dst_path):
    # rb 读二进制，wb 写二进制
    with open(src_path, "rb") as f_in:
        content = f_in.read()
    with open(dst_path, "wb") as f_out:
        f_out.write(content)
    print(f"源文件大小：{len(content)} 字节")
    with open(dst_path, "rb") as f:
        print(f"目标文件大小：{len(f.read())} 字节")

# 替换成你本地图片路径
# copy_bin_file("test.jpg", "test_copy.jpg")

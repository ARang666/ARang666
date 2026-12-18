from pathlib import Path

def count_file_ext(dir_path):
    p = Path(dir_path)
    ext_count = {}
    file_total = 0
    for f in p.iterdir():
        if f.is_file():
            file_total += 1
            suffix = f.suffix.lower()
            ext_count[suffix] = ext_count.get(suffix, 0) + 1
    print(f"总文件数：{file_total}")
    print("扩展名统计：", ext_count)

# count_file_ext(".")

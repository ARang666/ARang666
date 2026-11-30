# 1.字符统计
s = input("请输入字符串：")
total = len(s)
letter = 0
digit = 0
space = 0
other = 0

for c in s:
    if c.isalpha():
        letter += 1
    elif c.isdigit():
        digit += 1
    elif c.isspace():
        space += 1
    else:
        other += 1

print(f"字符串总长度：{total}")
print(f"字母数量：{letter}")
print(f"数字数量：{digit}")
print(f"空格数量：{space}")
print(f"其他字符数量：{other}")

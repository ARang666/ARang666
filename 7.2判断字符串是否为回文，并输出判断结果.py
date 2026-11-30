# 2.回文判断
s = input("请输入字符串：")
# 去除空格、转小写
temp = s.replace(" ", "").lower()
if temp == temp[::-1]:
    print(f"【{s}】是回文字符串")
else:
    print(f"【{s}】不是回文字符串")

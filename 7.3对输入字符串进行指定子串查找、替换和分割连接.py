# 3.子串查找、替换、分割、连接
s = input("请输入原始字符串：")
find_sub = input("输入要查找的子串：")

if find_sub in s:
    print("找到该子串")
    rep_sub = input("输入替换为的子串：")
    s1 = s.replace(find_sub, rep_sub)
    print("替换后：", s1)

    split_char = input("输入分割符号：")
    lst = s1.split(split_char)
    print("分割得到列表：", lst)

    join_char = input("输入连接符：")
    s2 = join_char.join(lst)
    print("重新连接后：", s2)
else:
    print("未找到该子串")

# 5.加密解密 + 单词统计
text = input("请输入文本：")
choice = input("1-加密  2-解密，请选择：")
shift = 3

if choice == "2":
    shift = -3

res = ""
for c in text:
    if c.islower():
        res += chr((ord(c)-ord('a') + shift) % 26 + ord('a'))
    elif c.isupper():
        res += chr((ord(c)-ord('A') + shift) % 26 + ord('A'))
    else:
        res += c

if choice == "1":
    print("加密结果：", res)
else:
    print("解密结果：", res)

words = text.split()
print(f"单词数量：{len(words)}")
print("单词列表：", words)

class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    # __str__：打印对象时显示自定义文字
    def __str__(self):
        return f"《{self.title}》，共 {self.pages} 页"

    # __len__：len(对象) 返回页数
    def __len__(self):
        return self.pages

    # 运算符重载：+ 号，两本书页数相加
    def __add__(self, other):
        return Book(f"{self.title}+{other.title}", self.pages + other.pages)


b1 = Book("Python入门", 200)
b2 = Book("数据结构", 300)

print(b1)          # 自动调用 __str__
print("页数：", len(b1))  # 自动调用 __len__

b3 = b1 + b2       # 自动调用 __add__
print(b3)

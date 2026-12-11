# 图书父类
class Book:
    def __init__(self, book_id, name, author):
        self.book_id = book_id
        self.name = name
        self.author = author
        self.is_borrowed = False  # 是否借出

    def __str__(self):
        status = "已借出" if self.is_borrowed else "可借阅"
        return f"编号:{self.book_id} | 书名:{self.name} | 作者:{self.author} | 状态:{status}"

    # 借阅方法
    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            print(f"《{self.name}》借阅成功！")
        else:
            print(f"《{self.name}》已经被借出！")

    # 归还方法
    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            print(f"《{self.name}》归还成功！")
        else:
            print(f"《{self.name}》本来就在图书馆！")


# 子类：教材书，继承 Book
class TextBook(Book):
    def __init__(self, book_id, name, author, subject):
        super().__init__(book_id, name, author)
        self.subject = subject

    # 重写 __str__，多态体现
    def __str__(self):
        status = "已借出" if self.is_borrowed else "可借阅"
        return f"[教材] 编号:{self.book_id} | 书名:{self.name} | 科目:{self.subject} | 作者:{self.author} | 状态:{status}"


# 子类：小说书
class Novel(Book):
    def __init__(self, book_id, name, author, genre):
        super().__init__(book_id, name, author)
        self.genre = genre

    def __str__(self):
        status = "已借出" if self.is_borrowed else "可借阅"
        return f"[小说] 编号:{self.book_id} | 书名:{self.name} | 类型:{self.genre} | 作者:{self.author} | 状态:{status}"


# 图书馆管理类
class Library:
    def __init__(self):
        self.book_list = []

    # 添加图书
    def add_book(self, book):
        self.book_list.append(book)
        print("图书添加完成！")

    # 显示全部图书（多态：不同子类 __str__ 自动调用）
    def show_all_books(self):
        if len(self.book_list) == 0:
            print("图书馆没有图书！")
            return
        for book in self.book_list:
            print(book)

    # 根据编号查找图书
    def find_book(self, book_id):
        for book in self.book_list:
            if book.book_id == book_id:
                return book
        return None

    # 借阅图书
    def borrow_book(self, book_id):
        book = self.find_book(book_id)
        if book:
            book.borrow()
        else:
            print("找不到这本图书！")

    # 归还图书
    def return_book(self, book_id):
        book = self.find_book(book_id)
        if book:
            book.return_book()
        else:
            print("找不到这本图书！")


# 主程序测试
if __name__ == "__main__":
    lib = Library()

    # 添加不同类型图书
    b1 = TextBook(1, "Python程序设计", "张三", "计算机")
    b2 = Novel(2, "三体", "刘慈欣", "科幻")
    b3 = Book(3, "现代汉语", "王力")

    lib.add_book(b1)
    lib.add_book(b2)
    lib.add_book(b3)

    print("\n===== 全部图书 =====")
    lib.show_all_books()

    print("\n===== 借阅操作 =====")
    lib.borrow_book(1)
    lib.borrow_book(2)

    print("\n===== 借阅后列表 =====")
    lib.show_all_books()

    print("\n===== 归还操作 =====")
    lib.return_book(1)

    print("\n===== 最终列表 =====")
    lib.show_all_books()

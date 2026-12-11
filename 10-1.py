# 定义 Student 类
class Student:
    # __init__ 初始化方法，创建对象时自动调用
    def __init__(self, name, age, score):
        self.name = name      # 姓名属性
        self.age = age        # 年龄属性
        self.score = score    # 成绩属性

    # 普通方法：打印学生信息
    def show_info(self):
        print(f"姓名：{self.name}，年龄：{self.age}，成绩：{self.score}")

    # 方法：判断成绩是否及格
    def is_pass(self):
        if self.score >= 60:
            return "及格"
        else:
            return "不及格"


# 创建对象（实例化）
s1 = Student("张三", 18, 85)
s2 = Student("李四", 19, 52)

# 调用方法
s1.show_info()
print(s1.is_pass())
s2.show_info()
print(s2.is_pass())

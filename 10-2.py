# 父类（基类）
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("动物发出叫声")

# 子类 Dog，继承 Animal
class Dog(Animal):
    # 重写父类的 speak 方法
    def speak(self):
        print(f"{self.name} 汪汪叫")

# 子类 Cat，继承 Animal
class Cat(Animal):
    def speak(self):
        print(f"{self.name} 喵喵叫")


# 创建对象
a = Animal("普通动物")
d = Dog("小黄")
c = Cat("小花")

a.speak()
d.speak()
c.speak()

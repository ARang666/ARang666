class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("动物叫声")

class Dog(Animal):
    def speak(self):
        print(f"{self.name}：汪汪！")

class Cat(Animal):
    def speak(self):
        print(f"{self.name}：喵喵！")

class Bird(Animal):
    def speak(self):
        print(f"{self.name}：叽叽喳喳！")

# 统一函数，接收任意 Animal 对象，调用 speak
def make_sound(animal):
    animal.speak()

# 传入不同子类对象，同一个方法名，表现不同行为（多态）
animals = [Dog("小狗"), Cat("小猫"), Bird("小鸟")]
for ani in animals:
    make_sound(ani)

# 9-2.py  任务 2：默认参数、关键字参数、*args、**kwargs
def greet(name, greeting="你好", punct="！"):
    """默认参数：后两个不传就用默认值。"""
    return f"{greeting}，{name}{punct}"


def total(*args):
    """可变位置参数：想加几个数就加几个。"""
    return sum(args)


def profile(**kwargs):
    """可变关键字参数：任意多个 键=值。"""
    return "，".join(f"{k}={v}" for k, v in kwargs.items())


def mixed(a, b=2, *args, **kwargs):
    """四类参数一起用，顺序必须是 位置 → 默认 → *args → **kwargs。"""
    print(f"  a={a}, b={b}, args={args}, kwargs={kwargs}")


def append_bad(item, bucket=[]):
    """反例：默认值是可变对象，列表会在多次调用之间共享。"""
    bucket.append(item)
    return bucket


def append_good(item, bucket=None):
    """正例：默认值用 None，函数内部再新建列表。"""
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket


def main():
    print("① 默认参数")
    print(" ", greet("小明"))
    print(" ", greet("小明", "早上好"))
    print(" ", greet("小明", punct="。"))

    print("\n② 关键字参数（顺序无关）")
    print(" ", greet(punct="？", name="小红", greeting="晚上好"))

    print("\n③ *args")
    print("  total() =", total())
    print("  total(1, 2, 3) =", total(1, 2, 3))
    print("  total(*[1, 2, 3, 4]) =", total(*[1, 2, 3, 4]))   # 列表拆包传入

    print("\n④ **kwargs")
    print(" ", profile(name="小明", age=18, city="济南"))

    print("\n⑤ 四类参数混用")
    mixed(1)
    mixed(1, 3)
    mixed(1, 3, 5, 7)
    mixed(1, 3, 5, 7, level="高", verbose=True)

    print("\n⑥ 可变默认值的坑")
    print("  bad  第一次:", append_bad(1))
    print("  bad  第二次:", append_bad(2))
    print("  good 第一次:", append_good(1))
    print("  good 第二次:", append_good(2))


if __name__ == "__main__":
    main()
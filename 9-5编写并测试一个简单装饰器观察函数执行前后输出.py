# 9-5.py  任务 5：写一个装饰器，观察函数执行前后
import functools
import time


def log_calls(func):
    """装饰器：在原函数执行前后各打印一行，并统计耗时。"""
    @functools.wraps(func)          # 保留原函数的名字和文档字符串
    def wrapper(*args, **kwargs):
        parts = [str(a) for a in args]
        parts += [f"{k}={v!r}" for k, v in kwargs.items()]
        print(f"[执行前] 调用 {func.__name__}({', '.join(parts)})")

        start = time.perf_counter()
        result = func(*args, **kwargs)          # 真正执行原函数
        cost = (time.perf_counter() - start) * 1000

        print(f"[执行后] {func.__name__} 返回 {result!r}，耗时 {cost:.3f} ms")
        return result

    return wrapper


@log_calls                # 等价于 add = log_calls(add)
def add(a, b):
    """两数相加。"""
    return a + b


@log_calls
def summarize(n):
    """累加 0~n-1。"""
    return sum(range(n))


@log_calls
def greet(name, greeting="你好"):
    """带关键字参数的函数，验证装饰器能转发 kwargs。"""
    return f"{greeting}，{name}"


print("=== 调用 add ===")
print("结果：", add(3, 5))

print("\n=== 调用 summarize ===")
print("结果：", summarize(100000))

print("\n=== 调用 greet（带关键字参数）===")
print("结果：", greet("小明", greeting="早上好"))

print("\n=== 装饰器不改变函数身份信息 ===")
print("函数名：", add.__name__)
print("文档：", add.__doc__)
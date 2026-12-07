# 9-1.py  任务 1：把常用逻辑封装成函数
def my_max(numbers):
    """返回列表中的最大值，空列表返回 None。"""
    if not numbers:
        return None
    biggest = numbers[0]
    for n in numbers[1:]:
        if n > biggest:
            biggest = n
    return biggest


def is_prime(n):
    """判断 n 是否为素数。"""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def factorial(n):
    """阶乘（循环版，和任务 3 的递归版对照）。"""
    if n < 0:
        raise ValueError("阶乘不接受负数")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def fibonacci(count):
    """返回斐波那契数列的前 count 项。"""
    if count <= 0:
        return []
    seq = [0, 1]
    while len(seq) < count:
        seq.append(seq[-1] + seq[-2])
    return seq[:count]


def main():
    data = [3, 7, 2, 9, 5]
    print(f"my_max({data}) = {my_max(data)}")

    print("\n30 以内的素数：", [n for n in range(2, 31) if is_prime(n)])

    print("\n阶乘：")
    for n in (0, 1, 5, 10):
        print(f"  {n}! = {factorial(n)}")

    print("\n斐波那契前 12 项：", fibonacci(12))


if __name__ == "__main__":
    main()
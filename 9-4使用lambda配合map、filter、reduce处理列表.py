# 9-4.py  任务 4：lambda 配合 map() / filter() / reduce()
from functools import reduce


def main():
    nums = list(range(1, 11))
    print("原始列表：", nums)

    # map：对每个元素做映射
    squares = list(map(lambda x: x ** 2, nums))
    print("\n① map 求平方：", squares)

    # filter：保留满足条件的元素
    evens = list(filter(lambda x: x % 2 == 0, nums))
    print("② filter 取偶数：", evens)

    # reduce：两两累积成一个结果
    total = reduce(lambda a, b: a + b, nums)
    product = reduce(lambda a, b: a * b, range(1, 6))
    print(f"③ reduce 求和：{total}；reduce 求 1~5 的积（即 5!）：{product}")

    # 链式：先 filter，再 map，最后 reduce
    result = reduce(
        lambda a, b: a + b,
        map(lambda x: x ** 2, filter(lambda x: x % 2 == 0, nums))
    )
    print(f"\n④ 链式处理（偶数 → 平方 → 求和）：{result}")

    # lambda 作排序键
    words = ["banana", "Apple", "cherry", "date"]
    print("\n⑤ 用 lambda 当排序键：")
    print("  按长度：", sorted(words, key=lambda w: len(w)))
    print("  忽略大小写：", sorted(words, key=lambda w: w.lower()))

    # map + 条件表达式
    labels = list(map(lambda x: "奇" if x % 2 else "偶", nums))
    print("\n⑥ map + 条件表达式：", labels)


if __name__ == "__main__":
    main()
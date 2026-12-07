# 9-3.py  任务 3：递归函数（阶乘 + 汉诺塔）
def factorial(n):
    """递归阶乘：终止条件是 n <= 1。"""
    if n < 0:
        raise ValueError("阶乘不接受负数")
    if n <= 1:                      # 终止条件，必须写在递归调用之前
        return 1
    return n * factorial(n - 1)     # 规模每次减 1，最终必然到达终止条件


def hanoi(n, source="A", helper="B", target="C", moves=None):
    """汉诺塔：把 n 个盘子从 source 借助 helper 移到 target。

    moves 默认用 None 而不是 []，避免踩任务 2 里那个可变默认值的坑。
    """
    if moves is None:
        moves = []
    if n <= 0:
        return moves
    if n == 1:                      # 终止条件：只剩一个盘子，直接搬
        moves.append(f"{source} → {target}")
        return moves

    hanoi(n - 1, source, target, helper, moves)   # 先把上面 n-1 个挪到辅助柱
    moves.append(f"{source} → {target}")          # 再搬最大的那个
    hanoi(n - 1, helper, source, target, moves)   # 最后把 n-1 个搬到目标柱
    return moves


def main():
    print("① 递归阶乘")
    for n in (0, 1, 5, 10):
        print(f"  {n}! = {factorial(n)}")

    print("\n② 递归的展开过程（以 4! 为例）")
    for n in range(4, 0, -1):
        print(f"  {n}! = {n} × {n - 1}!")

    print("\n③ 汉诺塔 3 个盘子的搬运过程")
    steps = hanoi(3)
    for i, step in enumerate(steps, 1):
        print(f"  第 {i} 步：{step}")
    print(f"  共 {len(steps)} 步（公式 2ⁿ-1 = {2 ** 3 - 1}）")

    print("\n④ 盘子数对应的步数")
    for n in range(1, 7):
        print(f"  {n} 个盘子 → {len(hanoi(n))} 步")


if __name__ == "__main__":
    main()
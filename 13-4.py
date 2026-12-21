import pdb

def sum_positive(lst):
    total = 0
    pdb.set_trace()   # 在此处中断，进入调试
    for num in lst:
        if num < 0:   # 逻辑错误：本意是 num > 0
            total += num
    return total

def task4():
    print(sum_positive([1, -2, 3, 4]))

if __name__ == "__main__":
    task4()

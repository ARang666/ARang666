def calc_avg(scores):
    assert len(scores) > 0, "分数列表不能为空"
    assert all(isinstance(x, (int, float)) for x in scores), "分数必须是数字"
    return sum(scores) / len(scores)

def task3():
    try:
        print(calc_avg([80, 90, 75]))
        print(calc_avg([]))
    except AssertionError as e:
        print("断言失败：", e)

if __name__ == "__main__":
    task3()

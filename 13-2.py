class AgeError(Exception):
    """自定义异常：年龄不合法"""
    pass

def check_age(age):
    if not isinstance(age, int):
        raise TypeError("年龄必须是整数")
    if age < 0 or age > 120:
        raise AgeError(f"年龄 {age} 不合法")
    return age

def task2():
    try:
        res = check_age(150)
    except AgeError as e:
        print("自定义异常：", e)
    except TypeError as e:
        print("类型异常：", e)
    else:
        # 没有异常才执行
        print("校验成功，年龄：", res)
    finally:
        # 无论是否异常都会执行
        print("===== finally 执行完毕 =====")

if __name__ == "__main__":
    task2()

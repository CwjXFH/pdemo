from contextlib import contextmanager


def NoneValue(func):
    def return_none(*args):
        return None
        # return func(*args)

    return return_none


@NoneValue
def t_sum(left, right):
    return left + right


print(t_sum)
print(NoneValue(t_sum)(1, 2))
print(t_sum(1, 2))

print(callable(t_sum))


# 用@contextmanager装饰生成器函数，实现上下文管理器
@contextmanager
def simple_context():
    # 1. yield之前：进入上下文时执行（对应__enter__）
    print("进入上下文：执行前置操作")
    # yield的值会传给as后的变量
    yield "这是上下文返回的值"
    # 2. yield之后：退出上下文时执行（对应__exit__，即使异常也会执行）
    print("退出上下文：执行后置操作")


if __name__ == "__main__":
    with simple_context() as res:
        print(f"上下文内的逻辑，获取到的值：{res}")
        # 即使这里抛异常，yield后的代码也会执行
        # raise ValueError("测试异常")

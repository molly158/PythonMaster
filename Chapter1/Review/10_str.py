class Car:
    def __init__(self,color,number):
        self.color=color
        self.number=number

    def __str__(self):
        # 字符串只能和字符串拼接
        #1. 必须用return返回字符串
        #2. 用f-string写法
        # return f"车的颜色:{self.color}, 轮胎个数：{self.number}"
        return "车的颜色:" + self.color + ", 轮胎个数："+ str(self.number)
car=Car("red",1)
# 如果实现了__str__ print就会自动调用该魔法方法
print(car)
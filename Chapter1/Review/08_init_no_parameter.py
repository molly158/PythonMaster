class Car:
    # 初始化：无参数，类内部直接赋值
    # 创建对象的时候自动调用，初始化属性值
    def __init__(self):
        self.color="Black"
        self.number=3

    # 类内部获取属性：self.属性
    def show(self):
        print(f"车的颜色：{self.color}")
        print(f"轮胎数：{self.number}")

car = Car()
print(f"类外部访问属性：{car.color}")
car.show()
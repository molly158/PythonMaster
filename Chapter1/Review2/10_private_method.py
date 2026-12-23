class Master(object):
    def __init__(self):
        self.kongfu = '煎饼果子方法'

    def make_cake(self):
        print(f'运用{self.kongfu}制作煎饼果子')


class School(object):
    def __init__(self):
        self.kongfu = "学校煎饼果子方法"

    def make_cake(self):
        print(f'运用{self.kongfu}制作煎饼果子')


class Prentice(School, Master):
    def __init__(self):
        self.kongfu = "徒弟煎饼果子方法"

    #私有方法
    def __make_cake(self):
        print(f'运用{self.kongfu}制作煎饼果子')

    #公共方法，在内部调用私有方法
    def make(self):
        self.__make_cake()

class Follower(Prentice):
    pass

tom = Follower()
print(tom.kongfu)
#tom.__make_cake()
tom.make()

#封装：将属性和方法写到类的里面的操作
#私有方法和属性 不继承给子类
#在属性和方法前面加上__，就可以设置私有属性或方法

#获取私有属性的方法：
#定义方法名 get_xx 用来获取私有属性
#定义方法名 set_xx 用来修改私有属性

##获取私有方法的方法：
#设置一个公有方法来访问私有方法

#总结：私有属性的方法只能在类的内部使用 不能在类的外部使用
#如果想在类的外部使用需要通过公共接口

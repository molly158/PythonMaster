class School(object):
    def __init__(self):
        self.kongfu = "学校煎饼果子方法"

    def make_cake(self):
        print(f'运用{self.kongfu}制作煎饼果子')


class Prentice(School):
    def __init__(self):
        self.kongfu = "徒弟煎饼果子方法"

    def make_cake(self):
        print(f'运用{self.kongfu}制作煎饼果子')

    def make_old_cake(self):
        # 方法1:类名修改
        # 传self，可以指定哪个父类，多继承时使用
        School.__init__(self)
        School.make_cake(self)
        # 方法2:使用super
        #不用传self
        # super 不能传self，不能指定哪个父类，自动查找父类 适合单继承使用 多继承不建议
        super().__init__()
        super().make_cake()

tom=Prentice()
tom.make_old_cake()

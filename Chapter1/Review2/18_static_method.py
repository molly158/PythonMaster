class Game(object):
    #静态方法是需要@staticmethod来标识 它不需要定义任何特殊参数
    #没有self和cls
    @staticmethod
    def show_menu():
        print("="*20)
        print("[1] 开始游戏：")
        print("[2] 暂停：")
        print("[0] 结束：")
#类名访问
Game.show_menu()

#对象名访问
game=Game()
game.show_menu()

#1. 实际方法：（methode d instance) 用于操作具体的对象
#对象.方法()
#2. 类方法（methode de classe）：用于访问和修改类本身的属性
#类名.方法()
#3. 静态方法（methode statique）：不需要访问对象，不用自动接收类本身，就像一个普通函数

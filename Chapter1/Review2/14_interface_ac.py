#标准：抽象类
class AC:
    def cool_wind(self):
        pass
    def hot_wind(self):
        pass
    def swing_l_r(self):
        pass

#厂家1:midea
class Midea_AC(AC):
    def cool_wind(self):
        print("美的核心制冷科技")

    def hot_wind(self):
        print("美的电热加热")

    def swing_l_r(self):
        print("美的无风左右摆风")


# 厂家1:格力
class Gree_AC(AC):
    def cool_wind(self):
        print("格力核心制冷科技")

    def hot_wind(self):
        print("格力电热加热")

    def swing_l_r(self):
        print("格力静音左右摆风")

def make_cool(ac:AC):
    ac.cool_wind()

midea_ac=Midea_AC()
gree_ac=Gree_AC()

make_cool(midea_ac)
make_cool(gree_ac)
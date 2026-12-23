class HeroFighter(object):
    def power(self):
        return 60

class AdvHeroFighter(HeroFighter):
    def power(self):
        return 80

class EnemyFighter(object):
    def attack(self):
        return 70

#搭建一个对战平台
def object_play(herofighter:HeroFighter,enemyfighter:EnemyFighter):
    if herofighter.power() > enemyfighter.attack():
        print("胜利")
    else:
        print("失败")

if __name__ == '__main__':
    myherofighter=HeroFighter()
    myadvherofighter=AdvHeroFighter()
    myenemyfighter=EnemyFighter()

    #一代战机
    object_play(myherofighter,myenemyfighter)

    #二代战机
    object_play(myadvherofighter,myenemyfighter)


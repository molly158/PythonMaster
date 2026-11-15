class Student:

    def __init__(self, name, weight):
        self.name = name
        self.weight= weight

    def run(self):
        self.weight = self.weight - 0.5
        print(f"{self.name}跑步一次，减少0.5kg，当前体重为{self.weight}kg。")

    def eat(self):
        self.weight = self.weight + 2
        print(f"{self.name}大吃大喝一次，增加2kg，当前体重为{self.weight}kg。")

student=Student("小明",100)
student.run()
student.eat()
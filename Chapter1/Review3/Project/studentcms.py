from Chapter1.Review3.Project import student
from student import Student
import time

class StudentCms(object):
    def __init__(self):
        self.student_list=[]

    def show_operate_view(self):
        print("*"*20)
        print("本学生管理系统v2.0可完成如下操作：")
        print("\t1.添加学生; ")
        print("\t2.修改学生; ")
        print("\t3.删除学生; ")
        print("\t4.查询学生； ")
        print("\t5.显示所有学生； ")
        print("\t6.保存信息； ")
        print("\t5.退出系统。 ")
        print("*"*20)

    def add_student(self):
        name=input("名字：")
        age=input("age：")
        gender=input("gender：")
        mobile=input("联系方式：")
        description=input("描述：")
        #2.创建学员对象
        student=Student(name,age,gender,mobile,description)
        self.student_list.append(student)
        print("添加完毕!")

    def show_all_student(self):
        for student in self.student_list:
            print(f"{student.name}, {student.age}, {student.gender}, {student.mobile}, {student.description}")

    def start(self):
        print("系统启动中，请稍等...")
        time.sleep(3)
        while True:
            self.show_operate_view()
            number=int(input("请输入你要操作的序号："))
            if number==1:
                print("---------1.添加学生---------")
                self.add_student()
            elif number == 2:
                print("---------2.修改学生---------")
                self.update_student()
            elif number == 3:
                print("---------3.删除学生---------")
                self.del_student()
            elif number == 4:
                print("---------4.查询学生---------")
                self.query_student()
            elif number == 5:
                print("---------5.显示所有学生---------")
                self.show_all_student()
            elif number == 6:
                print("---------6.保存信息---------")
                self.save_student()
            elif number==0:
                print("---------0.退出系统---------")
                out_str=input("你是否真的确认退出(Y/N):\n")
                if out_str.lower()=="y":
                    time.sleep(3)
                    print("thanks you")
                    break
                else:
                    print("你输入的序号不存在，请重新输入...")



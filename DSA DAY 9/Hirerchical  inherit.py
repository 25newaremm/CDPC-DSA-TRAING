class A:
    def showA(self):
        print("I am in class A")

class B(A):
    def showB(self):
        print("I am in class B")

class C(A):
    def showC(self):
        print("I am in class C")



obj1 = B()
obj1.showA()
obj1.showB()

print()

obj2 = C()
obj2.showA()
obj2.showC()
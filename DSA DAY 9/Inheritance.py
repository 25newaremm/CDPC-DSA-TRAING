class A:
    def ShowA(self):
        print("I am in class A")

class B(A):
    def ShowB(self):
        print("I am in class B")  
        
if __name__=='__main__':
   obj=B()
   obj.ShowA()
   obj.ShowB()                   
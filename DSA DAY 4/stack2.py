import sys

class Stack:

    def __init__(self):
        self.stack = []
        self.top = -1
        self.CAPACITY = 10

    def isFull(self):
        if self.top == self.CAPACITY - 1:
            return True
        else:
            return False

    def isEmpty(self):
        if self.top == -1:
            return True
        else:
            return False

    def push(self, ele):
        if self.isFull():
            print("Stack is full")
        else:
            self.top = self.top + 1
            self.stack.append(ele)

    def pop(self):
        if self.isEmpty():
            print("Stack is empty")
            return None
        else:
            ele = self.stack.pop()
            self.top = self.top - 1
            return ele

    def peek(self):
        if self.isEmpty():
            print("Stack is empty")
        else:
            print("Top element is:", self.stack[self.top])

    def traverse(self):
        if self.isEmpty():
            print("Stack is empty")
        else:
            print("Stack elements are:")
            for i in range(self.top, -1, -1):
                print(self.stack[i])


if __name__ == '__main__':

    arr = [234, 235, 235, 235, 235, 5]

    print("Original Array:")
    print(arr)

    obj = Stack()

    for i in arr:
        obj.push(i)

    reversed_arr = []

    while not obj.isEmpty():
        reversed_arr.append(obj.pop())

    print("Reversed Array:")
    print(reversed_arr) 
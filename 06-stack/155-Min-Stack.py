class Stack:
  def __init__(self):
    self.stack = []
    self.minStack = []

  def push(self, val):
    self.stack.append(val)
    val = min(val, self.minStack[-1] if self.minStack else val)
    self.minStack.append(val)

  def pop(self):
    self.stack.pop()
    self.minStack.pop()

  def top(self):
    return self.stack[-1]

  def getMin(self):
    return self.minStack[-1]

obj = Stack()
obj.push(1)
obj.push(2)
obj.push(5)
obj.push(-2)
obj.pop()
param_3 = obj.top()
param_4 = obj.getMin()

print(param_4)
print(param_3)
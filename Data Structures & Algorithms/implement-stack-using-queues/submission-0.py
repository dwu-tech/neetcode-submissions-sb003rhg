class MyStack:

    def __init__(self):
        self.q = collections.deque()
        self.q2 = collections.deque()
        

    def push(self, x: int) -> None:
        if len(self.q) == 0 and len(self.q2) == 0:
            self.q.append(x)
            return
        if len(self.q) > 0:
            self.q2.append(x)
            while len(self.q) > 0:
                self.q2.append(self.q.popleft())
        elif len(self.q2) >0:
            self.q.append(x)
            while len(self.q2)>0:
                self.q.append(self.q2.popleft())
        

        

    def pop(self) -> int:
        if len(self.q) > 0:
            return self.q.popleft()
        else:
            return self.q2.popleft()
        

    def top(self) -> int:
        if len(self.q) > 0:
            return self.q[0]
        else:
            return self.q2[0]
        

    def empty(self) -> bool:
        if len(self.q) > 0 or len(self.q2) > 0:
            return False
        return True
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()
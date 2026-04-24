class StackAllocator:
    def __init__(self, size):
        self.size = size
        self.stack = [None] * size
        self.top = -1

    # 🔹 PUSH (allocate memory)
    def push(self, value):
        if self.top == self.size - 1:
            print("Stack Overflow! Cannot allocate more memory.")
            return

        self.top += 1
        self.stack[self.top] = value
        print(f"Allocated '{value}' at position {self.top}")

    # 🔹 POP (deallocate memory)
    def pop(self):
        if self.top == -1:
            print("Stack Underflow! No memory to deallocate.")
            return

        removed = self.stack[self.top]
        print(f"Deallocated '{removed}' from position {self.top}")
        self.stack[self.top] = None
        self.top -= 1

    # 🔹 Display stack
    def display(self):
        print("\nCurrent Stack:")
        for i in range(self.top, -1, -1):
            print(f"| {self.stack[i]} |")
        print("------")


# 🔹 MAIN
if __name__ == "__main__":
    stack = StackAllocator(5)

    stack.push("A")
    stack.push("B")
    stack.push("C")

    stack.display()

    stack.pop()
    stack.display()
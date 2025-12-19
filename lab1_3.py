from collections import deque

# =========================================
# Дасгал 1 — Stack-ийг жагсаалтаар дүрслэх
# =========================================
class Stack:
    def __init__(self):
        self._list = []

    def push(self, element):
        self._list.append(element)

    def pop(self):
        if self.is_empty():
            return None
        return self._list.pop()

    def top(self):
        if self.is_empty():
            return None
        return self._list[-1]

    def __len__(self):
        return len(self._list)

    def is_empty(self):
        return len(self) == 0

    def __str__(self):
        return "Stack: " + str(self._list)

    # PDF дээр "stack.length()" гэж туршдаг тул alias нэмж өгсөн
    def length(self):
        return len(self)


def exercise_1_stack_test():
    print("\n=== Дасгал 1: Stack (ADT) ===")
    stack = Stack()
    stack.push('T1')
    stack.push('T2')
    stack.push('T3')

    print('stack:', stack)
    print('stack.is_empty():', stack.is_empty())
    print('stack.length():', stack.length())
    print('stack.top():', stack.top())
    print('stack.pop():', stack.pop())
    print('stack:', stack)


# =========================================
# Дасгал 2 — collections.deque ашиглан дараалал
# Өгөгдсөн утгуудыг зөв эрэмбэлсэн дараалал байхаар оруулах
# =========================================
def exercise_2_sorted_queue():
    print("\n=== Дасгал 2: deque (sorted queue) ===")
    data = [5, 1, 3, 2, 4]  # хүсвэл өөр утга өгч болно
    q = deque()

    for x in sorted(data):
        q.append(x)

    print("Input data:", data)
    print("Sorted queue:", q)


# =========================================
# Дасгал 3 — listOne(сондгой индекс) + listTwo(тэгш индекс) -> listThree
# =========================================
def exercise_3_list_three():
    print("\n=== Дасгал 3: ListThree гаргах ===")
    listOne = [3, 6, 9, 12, 15, 18, 21]
    listTwo = [4, 8, 12, 16, 20, 24, 28]

    listThree = []
    for i in range(len(listOne)):
        if i % 2 == 1:            # listOne -> сондгой индекс
            listThree.append(listOne[i])
        if i % 2 == 0:            # listTwo -> тэгш индекс
            listThree.append(listTwo[i])

    print("listOne :", listOne)
    print("listTwo :", listTwo)
    print("listThree:", listThree)


# =========================================
# MAIN
# =========================================
if __name__ == "__main__":
    exercise_1_stack_test()
    exercise_2_sorted_queue()
    exercise_3_list_three()

class Stack:
    def __init__(self):
        self._items = []

    def is_empty(self):
        return len(self._items) == 0

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def size(self):
        return len(self._items)


def is_balanced(brackets: str) -> bool:
    pairs = {')': '(', ']': '[', '}': '{'}
    openers = set(pairs.values())

    stack = Stack()

    for ch in brackets:
        if ch in openers:
            stack.push(ch)
        elif ch in pairs:
            if stack.is_empty():
                return False
            if stack.pop() != pairs[ch]:
                return False
        else:
            continue

    return stack.is_empty()


def main():
    s = input().strip()
    print("Сбалансированно" if is_balanced(s) else "Несбалансированно")


if __name__ == "__main__":
    main()
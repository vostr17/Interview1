from typing import Any, List

class Stack:
    def __init__(self):
        self.items: List[Any] = []

    def push(self, item: Any) -> None:
        """
        Добавляет новый элемент на вершину стека.
        Метод ничего не возвращает
        """
        self.items.append(item)

    def is_empty(self) -> bool:
        """
        Проверяет стек на пустоту
        :return:
        True - если стек пустой.
        False - если стек не пустой.
        """
        return self.items == []

    def pop(self) -> Any:
        """
        Удаляет верхний элемент стека. Стек изменяется.
        :return:
        Верхний элемент стека
        """
        if not self.is_empty():
            return self.items.pop()
        else:
            return None

    def peek(self) -> Any:
        """

        :return:
        Возвращает верхний элемент стека
        """
        if not self.is_empty():
            return self.items[len(self.items) - 1]
        else:
            return None

    def size(self) -> int:
        """
        Возвращает количество элементов в стеке
        :return:
        Количество элементов в стеке
        """
        return len(self.items)

dict_staples = {')': '(', ']':'[', '}': '{'}

def is_staples_balance(string_staples: str) -> bool:
    """
    Анализирует строку из последовательности скобок на сбалансированность.
    :return:
    True - строка сбалансированная
    False - строка несбалансированная
    """
    if len(string_staples) % 2 != 0:
        return False

    ss = Stack()

    for char in string_staples:
        if char in '([{':
            ss.push(char)
        elif not ss.is_empty() and ss.peek() == dict_staples[char]:
            ss.pop()
        else:
            return False

    if ss.is_empty():
        return True
    else:
        return False

if __name__ == "__main__":

    strings: List[str] = [
        '(((([{}]))))',
        '[([])((([[[]]])))]{()}',
        '{{[()]}}',
        '}{}',
        '{{[(])]}}',
        '[[{())}]'
    ]
    for st in strings:
        print("Сбалансированно" if is_staples_balance(st) else "Несбалансированно")


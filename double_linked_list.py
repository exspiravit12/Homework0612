class Node:
    def __init__(self, data, next_node=None, prev_node=None):
        self.data = data
        self.next_node = next_node
        self.prev_node = prev_node


class LinkedList:

    def __init__(self):
        self.head = None
        self.tail = None

    def insert_at_head(self, data):
        new_node = Node(data)
        if self.head is None:
            self.tail = new_node
        else:
            new_node.next_node = self.head  # работа с текущей головой
            self.head.prev_node = new_node  # работа с текущей головой
        self.head = new_node
        print(f"Теперь в голове узел с данными {self.head.data}")

    def insert_at_tail(self, data):
        new_node = Node(data)
        if self.head is None:
            # return self.insert_at_head(data)
            self.head = new_node
        else:
            self.tail.next_node = new_node
            new_node.prev_node = self.tail
        self.tail = new_node
        print(f"Теперь в хвосте узел с данными {self.tail.data}")

    def remove_from_head(self):
        removed_node = self.head
        self.head = self.head.next_node
        self.head.prev_node = None
        print(f"Были удалены данные {removed_node.data} из головы списка.\nТеперь голова списка {self.head.data}")
        return removed_node.data

    def remove_from_tail(self):
        removed_node = self.tail
        self.tail = self.tail.prev_node
        self.tail.next_node = None
        print(f"Были удалены данные {removed_node.data} из хвоста списка.\nТеперь хвост списка {self.tail.data}")
        return removed_node.data

    def print_ll_from_head(self):
        current_node = self.head
        while current_node is not None:
            print(current_node.data)
            current_node = current_node.next_node
        print("Список выведен с начала")


class ExtendedLinkedList(LinkedList):

    def print_ll_from_tail(self):
        current_node = self.tail
        while current_node is not None:
            print(current_node.data)
            current_node = current_node.prev_node
        print("Список выведен с конца")

    def insert_at_index(self, index, data):
        if not isinstance(index, int):
            raise TypeError("Индекс должен быть целым числом")

        length = self.len_ll()
        if index < 0 or index > length:
            raise IndexError("Неверный индекс")

        if index == 0:
            self.insert_at_head(data)
            return
        if index == length:
            self.insert_at_tail(data)
            return

        current_node = self.head
        for _ in range(index):
            current_node = current_node.next_node

        new_node = Node(data)
        new_node.prev_node = current_node.prev_node
        new_node.next_node = current_node

        current_node.prev_node.next_node = new_node
        current_node.prev_node = new_node

    def _remove_node(self, current_node):
        if current_node.prev_node is None:
            self.head = current_node.next_node
        else:
            current_node.prev_node.next_node = current_node.next_node

        if current_node.next_node is None:
            self.tail = current_node.prev_node
        else:
            current_node.next_node.prev_node = current_node.prev_node

        current_node.next_node = None
        current_node.prev_node = None
        return current_node.data

    def remove_node_index(self, index):
        if not isinstance(index, int):
            raise TypeError("Индекс должен быть целым числом")
        if index < 0 or index >= self.len_ll():
            raise IndexError("Неверный индекс")

        current_node = self.head
        for _ in range(index):
            current_node = current_node.next_node

        return self._remove_node(current_node)

    def remove_node_data(self, data):
        current_node = self.head
        while current_node is not None:
            if current_node.data == data:
                return self._remove_node(current_node)
            current_node = current_node.next_node
        return None

    def len_ll(self):
        current_node = self.head
        length = 0

        while current_node is not None:
            length += 1
            current_node = current_node.next_node

        return length

    def contains_from_head(self, data):
        current_node = self.head

        while current_node is not None:
            if current_node.data == data:
                return True
            current_node = current_node.next_node

        return False

    def contains_from_tail(self, data):
        current_node = self.tail

        while current_node is not None:
            if current_node.data == data:
                return True
            current_node = current_node.prev_node

        return False

    def contains_from(self, data, from_tail=False):
        if from_tail:
            return self.contains_from_tail(data)
        return self.contains_from_head(data)

    def remove_from_head(self):
        if self.head is None:
            raise IndexError("Список пуст")
        if self.head is self.tail:
            return self._remove_node(self.head)
        return super().remove_from_head()

    def remove_from_tail(self):
        if self.tail is None:
            raise IndexError("Список пуст")
        if self.head is self.tail:
            return self._remove_node(self.tail)
        return super().remove_from_tail()


if __name__ == "__main__":
    ll = ExtendedLinkedList()
    ll.insert_at_head(10)
    ll.insert_at_tail(30)
    ll.insert_at_index(1, 20)

    ll.print_ll_from_head()
    ll.print_ll_from_tail()

    print(ll.len_ll())
    print(ll.contains_from_head(20))
    print(ll.contains_from_tail(30))
    print(ll.contains_from(10, from_tail=True))

    ll.remove_node_index(1)
    ll.remove_node_data(30)
    ll.print_ll_from_head()

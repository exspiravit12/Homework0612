import unittest

from io import StringIO
from contextlib import redirect_stdout
from double_linked_list import ExtendedLinkedList


class TestExtendedLinkedList(unittest.TestCase):

    def test_len_ll(self):
        ll = ExtendedLinkedList()
        ll.insert_at_tail(10)
        ll.insert_at_tail(20)

        self.assertEqual(ll.len_ll(), 2)
    def test_insert_at_index(self):
        ll = ExtendedLinkedList()
        ll.insert_at_tail(10)
        ll.insert_at_tail(30)
        ll.insert_at_index(1, 20)

        self.assertEqual(ll.head.next_node.data, 20)
        self.assertEqual(ll.len_ll(), 3)

    def test_remove_node_index(self):
        ll = ExtendedLinkedList()
        ll.insert_at_tail(10)
        ll.insert_at_tail(20)

        self.assertEqual(ll.remove_node_index(0), 10)
        self.assertEqual(ll.head.data, 20)
        self.assertEqual(ll.len_ll(), 1)

    def test_remove_node_data(self):
        ll = ExtendedLinkedList()
        ll.insert_at_tail(10)
        ll.insert_at_tail(20)

        self.assertEqual(ll.remove_node_data(20), 20)
        self.assertEqual(ll.len_ll(), 1)
        self.assertIsNone(ll.remove_node_data(50))

    def test_contains_from_head(self):
        ll = ExtendedLinkedList()
        ll.insert_at_tail(10)

        self.assertTrue(ll.contains_from_head(10))
        self.assertFalse(ll.contains_from_head(50))

    def test_contains_from_tail(self):
        ll = ExtendedLinkedList()
        ll.insert_at_tail(10)

        self.assertTrue(ll.contains_from_tail(10))
        self.assertFalse(ll.contains_from_tail(50))

    def test_contains_from(self):
        ll = ExtendedLinkedList()
        ll.insert_at_tail(10)

        self.assertTrue(ll.contains_from(10))
        self.assertTrue(ll.contains_from(10, True))

    def test_print_ll_from_tail(self):
        ll = ExtendedLinkedList()
        ll.insert_at_tail(10)
        ll.insert_at_tail(20)

        output = StringIO()

        with redirect_stdout(output):
            ll.print_ll_from_tail()

        self.assertEqual(
            output.getvalue(),
            "20\n10\nСписок выведен с конца\n"
        )

    def test_insert_at_edges(self):
        ll = ExtendedLinkedList()
        ll.insert_at_index(0, 20)
        ll.insert_at_index(0, 10)
        ll.insert_at_index(2, 30)

        self.assertEqual(ll.head.data, 10)
        self.assertEqual(ll.tail.data, 30)
        self.assertEqual(ll.len_ll(), 3)

    def test_invalid_index(self):
        ll = ExtendedLinkedList()

        with self.assertRaises(IndexError):
            ll.insert_at_index(5, 10)

        with self.assertRaises(IndexError):
            ll.remove_node_index(0)

        with self.assertRaises(TypeError):
            ll.insert_at_index("1", 10)

        with self.assertRaises(TypeError):
            ll.remove_node_index("1")

    def test_remove_middle(self):
        ll = ExtendedLinkedList()
        ll.insert_at_tail(10)
        ll.insert_at_tail(20)
        ll.insert_at_tail(30)

        self.assertEqual(ll.remove_node_index(1), 20)
        self.assertIs(ll.head.next_node, ll.tail)
        self.assertIs(ll.tail.prev_node, ll.head)

    def test_remove_from_head_and_tail(self):
        ll = ExtendedLinkedList()
        ll.insert_at_tail(10)
        ll.insert_at_tail(20)
        ll.insert_at_tail(30)

        self.assertEqual(ll.remove_from_head(), 10)
        self.assertEqual(ll.remove_from_tail(), 30)
        self.assertEqual(ll.remove_from_head(), 20)
        self.assertEqual(ll.len_ll(), 0)

        ll.insert_at_tail(50)
        self.assertEqual(ll.remove_from_tail(), 50)

        with self.assertRaises(IndexError):
            ll.remove_from_head()

        with self.assertRaises(IndexError):
            ll.remove_from_tail()


if __name__ == "__main__":
    unittest.main()
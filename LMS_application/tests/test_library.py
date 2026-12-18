import unittest

from library.library import Library


class LibraryTests(unittest.TestCase):
    def setUp(self):
        self.library = Library("City Library")
        self.library.add_book(1, "Python Basics", "Alice", quantity=2)
        self.library.add_member(10, "Bob")

    def test_borrow_and_return(self):
        self.assertTrue(self.library.borrow_book(10, 1))
        self.assertEqual(self.library.get_book(1).quantity, 1)
        self.assertTrue(self.library.return_book(10, 1))
        self.assertEqual(self.library.get_book(1).quantity, 2)
        self.assertFalse(self.library.return_book(10, 1))

    def test_duplicate_borrow_preserves_inventory(self):
        self.assertTrue(self.library.borrow_book(10, 1))
        self.assertFalse(self.library.borrow_book(10, 1))
        self.assertEqual(self.library.get_book(1).quantity, 1)

    def test_missing_records(self):
        self.assertFalse(self.library.borrow_book(99, 1))
        self.assertFalse(self.library.return_book(10, 99))

    def test_search_is_case_insensitive(self):
        self.assertEqual(len(self.library.search_books("PYTHON")), 1)

    def test_invalid_quantity(self):
        with self.assertRaises(ValueError):
            self.library.add_book(2, "Other", "Author", 0)


if __name__ == "__main__":
    unittest.main()

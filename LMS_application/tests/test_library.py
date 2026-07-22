import unittest

from library.library import Library


class LibraryTests(unittest.TestCase):
    def test_borrow_and_return_flow(self):
        library = Library("City Library")
        library.add_book(1, "Python Basics", "Alice", quantity=1)
        library.add_member(10, "Bob")

        self.assertTrue(library.borrow_book(10, 1))
        self.assertFalse(library.borrow_book(10, 1))
        self.assertTrue(library.return_book(10, 1))


if __name__ == "__main__":
    unittest.main()

from library.library import Library


def read_number(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
        except ValueError:
            pass
        print("Please enter a positive whole number.")


def main():
    library = Library("City Library")

    while True:
        print("\n--- Library menu ---")
        print("1. Add Book")
        print("2. List Books")
        print("3. Search Books")
        print("4. Add Member")
        print("5. List Members")
        print("6. Borrow Book")
        print("7. Return Book")
        print("0. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            book_id = read_number("Book ID: ")
            title = input("Title: ")
            author = input("Author: ")
            qty = read_number("Quantity: ")
            library.add_book(book_id, title, author, qty)
            print("Book added successfully")

        elif choice == "2":
            for book in library.list_books():
                print(book)

        elif choice == "3":
            query = input("Search title: ")
            result = library.search_books(query)
            for book in result:
                print(book)

        elif choice == "4":
            member_id = read_number("Member ID: ")
            name = input("Name: ")
            library.add_member(member_id, name)
            print("Member added successfully")

        elif choice == "5":
            for member in library.list_members():
                print(member)

        elif choice == "6":
            member_id = read_number("Member ID: ")
            book_id = read_number("Book ID: ")
            if library.borrow_book(member_id, book_id):
                print("Borrowed successfully")
            else:
                print("Borrow failed")

        elif choice == "7":
            member_id = read_number("Member ID: ")
            book_id = read_number("Book ID: ")
            if library.return_book(member_id, book_id):
                print("Returned successfully")
            else:
                print("Return failed")

        elif choice == "0":
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()

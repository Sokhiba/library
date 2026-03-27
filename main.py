from services.library_service import LibraryService

service = LibraryService()

while True:
    print("\n--- Library System ---")
    print("1. Add Book")
    print("2. Show Books")
    print("3. Add User")
    print("4. Show Users")
    print("5. Borrow Book")
    print("6. Return Book")
    print("0. Exit")

    choice = input("Choose: ")

    if choice == "1":
        title = input("Title: ")
        author = input("Author: ")
        service.add_book(title, author)

    elif choice == "2":
        service.show_books()

    elif choice == "3":
        name = input("User name: ")
        service.add_user(name)

    elif choice == "4":
        service.show_users()

    elif choice == "5":
        user_id = int(input("User ID: "))
        book_id = int(input("Book ID: "))
        service.borrow_book(user_id, book_id)

    elif choice == "6":
        user_id = int(input("User ID: "))
        book_id = int(input("Book ID: "))
        service.return_book(user_id, book_id)

    elif choice == "0":
        break

    else:
        print("Invalid choice!")
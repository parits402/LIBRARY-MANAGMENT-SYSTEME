# Library Management System.

from datetime import date, timedelta

books = []
fine = 20


# Add Book
def add_book():

    name = input("Enter book name: ")

    if name == "":
        print("Please enter book name!")
    else:
        book = {
            "name": name,
            "status": "Available",
            "student": "",
            "email": "",
            "prn": "",
            "issue": None,
            "due": None,
            "return": None,
            "fine": 0
        }

        books.append(book)
        print("Book added successfully!")


# Issue Book
def issue_book():

    name = input("Enter book name: ")
    found = False

    for book in books:

        if book["name"].lower() == name.lower():

            found = True

            if book["status"] == "Available":

                student = input("Enter student name: ")
                email = input("Enter email ID: ")
                prn = input("Enter PRN ID: ")

                if student == "" or email == "" or prn == "":
                    print("Please enter all student details!")
                    return

                today = date.today()
                due = today + timedelta(days=7)

                book["status"] = "Issued"
                book["student"] = student
                book["email"] = email
                book["prn"] = prn
                book["issue"] = today
                book["due"] = due
                book["return"] = None
                book["fine"] = 0

                print("\nBook issued successfully!")
                print("Student name:", student)
                print("Issue date:", today.strftime("%d-%m-%Y"))
                print("Due date:", due.strftime("%d-%m-%Y"))

                print("\nIMPORTANT NOTICE")
                print("Return the book within 7 days.")
                print("Late fine: Rs. 20 per day.")

                return

            else:
                print("Book is already issued!")
                return

    if found == False:
        print("Book not found!")


# Return Book
def return_book():

    name = input("Enter book name: ")
    student = input("Enter student name: ")
    prn = input("Enter PRN ID: ")

    found = False

    for book in books:

        if book["name"].lower() == name.lower():

            found = True

            if book["status"] == "Issued":

                if (book["student"].lower() == student.lower()
                        and book["prn"] == prn):

                    today = date.today()
                    due = book["due"]

                    late_days = (today - due).days

                    if late_days > 0:
                        total_fine = late_days * fine
                    else:
                        late_days = 0
                        total_fine = 0

                    book["status"] = "Available"
                    book["return"] = today
                    book["fine"] = total_fine

                    print("\nBook returned successfully!")
                    print("Book name:", book["name"])
                    print("Student name:", student)
                    print("PRN ID:", prn)
                    print("Issue date:", book["issue"].strftime("%d-%m-%Y"))
                    print("Due date:", due.strftime("%d-%m-%Y"))
                    print("Return date:", today.strftime("%d-%m-%Y"))
                    print("Late days:", late_days)
                    print("Total fine: Rs.", total_fine)

                    book["student"] = ""
                    book["email"] = ""
                    book["prn"] = ""

                else:
                    print("Incorrect student name or PRN ID!")

            else:
                print("Book is not issued!")

            return

    if found == False:
        print("Book not found!")


# Display Available Books
def display_books():

    print("\nAvailable Books:")
    found = False

    for book in books:

        if book["status"] == "Available":
            print(book["name"])
            found = True

    if found == False:
        print("No books available!")


# Display All Books
def display_all_books():

    print("\nAll Library Books:")

    if len(books) == 0:
        print("No books in library!")
        return

    for book in books:

        print("\nBook name:", book["name"])
        print("Status:", book["status"])

        if book["status"] == "Issued":

            print("Student name:", book["student"])
            print("Email ID:", book["email"])
            print("PRN ID:", book["prn"])
            print("Issue date:", book["issue"].strftime("%d-%m-%Y"))
            print("Due date:", book["due"].strftime("%d-%m-%Y"))

        elif book["return"] != None:

            print("Last return date:",
                  book["return"].strftime("%d-%m-%Y"))
            print("Last fine: Rs.", book["fine"])


# Search Book
def search_book():

    name = input("Enter book name to search: ")
    found = False

    for book in books:

        if name.lower() in book["name"].lower():

            print("\nBook found!")
            print("Book name:", book["name"])
            print("Status:", book["status"])

            if book["status"] == "Issued":
                print("Student name:", book["student"])
                print("PRN ID:", book["prn"])
                print("Due date:", book["due"].strftime("%d-%m-%Y"))

            found = True

    if found == False:
        print("Book not found!")


# Library Statistics
def library_statistics():

    total = 0
    available = 0
    issued = 0
    total_fine = 0

    for book in books:

        total = total + 1

        if book["status"] == "Available":
            available = available + 1
        else:
            issued = issued + 1

        total_fine = total_fine + book["fine"]

    print("\nLibrary Statistics:")
    print("Total books:", total)
    print("Available books:", available)
    print("Issued books:", issued)
    print("Total fine: Rs.", total_fine)


# Main Menu
while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add New Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Display Available Books")
    print("5. Display All Books")
    print("6. Search Book")
    print("7. Library Statistics")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        issue_book()

    elif choice == "3":
        return_book()

    elif choice == "4":
        display_books()

    elif choice == "5":
        display_all_books()

    elif choice == "6":
        search_book()

    elif choice == "7":
        library_statistics()

    elif choice == "8":
        print("Thank you for using Library Management System!")
        break

    else:
        print("Invalid choice!")
import json
import os
import ast  # Abstract Syntax Tree


class Library:
    def __init__(self, book):
        self.book = book

    def addBook(self):
        bookname = input("Enter Book Name: ").strip()
        booktitle = input("Enter Book Title: ").strip()
        bookauthor = input("Enter Book Author: ").strip()
        bookISBN = input("Enter ISBN: ").strip()

        if os.path.exists(f'{bookname}.txt'):
            print('Book Already Exists')
        else:
            # Create text file for the book
            with open(f'{bookname}.txt', 'w') as file:
                file.write(f"Title: {booktitle}\nAuthor: {bookauthor}\nISBN: {bookISBN}\n\n")

            # Load existing JSON records safely
            text = []
            if os.path.exists('books.json'):
                with open('books.json', 'r') as files:
                    try:
                        text = json.load(files)
                    except json.JSONDecodeError:
                        text = []

            # Add new book details
            books = {
                'bookname': bookname,
                'booktitle': booktitle,
                'bookauthor': bookauthor,
                'bookISBN': bookISBN,
                'Books quantity': self.book + 1
            }
            text.append(books)

            # Save updated list back to JSON
            with open('books.json', 'w') as files:
                json.dump(text, files, indent=4)

            print('Book Added Successfully')

    def removeBook(self):
        bookname = input("Enter Book Name: ").strip()

        if not os.path.exists(f'{bookname}.txt'):
            print('Book is not there')
        else:
            # Delete the text file
            os.remove(f'{bookname}.txt')

            # Update books.json to remove the record
            if os.path.exists('books.json'):
                with open('books.json', 'r') as files:
                    try:
                        test = json.load(files)
                    except json.JSONDecodeError:
                        test = []

                # Keep only books that don't match bookname
                test = [b for b in test if b.get(
                    'bookname') != bookname]  # b.get('bookname') it's another method of accessing a dictionary

                with open('books.json', 'w') as files:
                    json.dump(test, files, indent=4)

            print('Book Removed Successfully')

    def searchBook(self):
        bookname = input("Enter Book Name: ").strip()
        if os.path.exists(f'{bookname}.txt'):
            print('Book Exists')
        else:
            print('Book Not Found')

    def ViewAvailableBooks(self):
        print(os.listdir())

    def BorrowBook(self):
        bookname = input("Enter Book Name: ").strip()
        membership = int(input("Enter the days of started coming to the library: "))

        if not os.path.exists(f'{bookname}.txt'):
            print('Book Not Found')
        else:
            if membership >= 30:
                print('Book Borrowed Successfully')

                # Record borrow transaction in books.json
                test = []
                if os.path.exists('books.json'):
                    with open('books.json', 'r') as file:
                        try:
                            test = json.load(file)
                        except json.JSONDecodeError:
                            test = []

                books = {
                    'bookname': bookname,
                    'book quantity': self.book - 1
                }
                test.append(books)

                with open('books.json', 'w') as file:
                    json.dump(test, file, indent=4)
            else:
                print('You cannot borrow a book (membership less than 30 days)')

    def transactions(self):
        if not os.path.exists('books.json'):
            print('No transactions found.')
            return

        with open('books.json', 'r') as file:
            try:
                books = json.load(file)
                # Display JSON string representation parsed cleanly
                text = ast.literal_eval(str(books))
                print(text)
            except json.JSONDecodeError:
                print('Transaction log is empty or invalid.')

    def BookContent(self):
        bookname = input("Enter Book Name: ").strip()
        if not os.path.exists(f'{bookname}.txt'):
            print('Book Not Found')
        else:
            bookcontent = input("Enter Book Content: ")
            with open(f'{bookname}.txt', 'a') as file:
                file.write(bookcontent + "\n")
                print(f'Content of {bookname}.txt Added Successfully')

    def ViewContent(self):
        bookname = input("Enter Book Name: ").strip()
        if not os.path.exists(f'{bookname}.txt'):
            print('Book Not Found')
        else:
            with open(f'{bookname}.txt', 'r') as file:
                print(file.read())


class Customer(Library):
    def CustomerRegsitration(self):
        name = input("Enter Customer Name: ").strip()
        phone = input("Enter Customer Phone Number: ").strip()
        email = input("Enter Customer Email: ").strip()

        # Check if customer already exists in Registration.txt
        if os.path.exists('Registration.txt'):
            with open('Registration.txt', 'r') as file:
                if email in file.read():
                    print('Customer Already Exists')
                    return

        # Write customer data formatted as CSV line
        with open('Registration.txt', 'a') as file:
            file.write(f"{name},{phone},{email}\n")

        if email.strip().endswith('@gmail.com'):
            print("Customer's info looks correct")
        else:
            print("Check your information again they might be wrong somewhere")

    def SearchforCustomer(self):
        name = input("Enter Customer Name: ").strip()
        phone = input("Enter Customer Phone Number: ").strip()
        email = input("Enter Customer Email: ").strip()
        found = False

        if not os.path.exists('Registration.txt'):
            print('File does not exist')
        else:
            with open('Registration.txt', 'r') as file:
                for line in file:
                    parts = line.strip().split(',')
                    if len(parts) == 3:
                        c_name, c_phone, c_email = parts
                        if c_name == name and c_phone == phone and c_email == email:
                            found = True
                            break

            if found:
                print("Customer Found ")
            else:
                print("Customer Not Found")

    def ViewCustomer(self):
        if os.path.exists('Registration.txt'):
            with open('Registration.txt', 'r') as file:
                print(file.read())
        else:
            print("No customers found.")


# --- MENU INTERFACE ---
print('+++++++++++++++++WELCOME TO OUR LIBRARY++++++++++++++++')
try:
    book = 1000
    client = Customer(book)
    books = Library(book)

    while True:
        print("\nChoose between:")
        print("1. Customer")
        print("2. Book")
        option = int(input("Enter your choice: "))

        if option == 1:
            print("+++++++++++++Create a Customer++++++++++++")
            print("1.Register Customer")
            print("2.Search Customer")
            print("3.View Customer")
            print("4.Exit")
            choice = int(input("Enter what you want to do for a Customer(1-4): "))

            if choice == 1:
                print("Register Customer")
                client.CustomerRegsitration()
            elif choice == 2:
                print("Search Customer")
                client.SearchforCustomer()
            elif choice == 3:
                client.ViewCustomer()
            elif choice == 4:
                continue
            else:
                print("Invalid Choice")

        elif option == 2:
            print('+++++++++Welcome to the book section++++++++++')
            print("1.Add Book")
            print("2.Borrow Book")
            print("3.Transaction history")
            print("4.Add Book Content")
            print("5.View Book Content")
            print("6.View Available Books")
            print("7.Search Books")
            print("8.Remove Book")
            print("9.Exit")
            choice = int(input("Enter What you want for the book: "))

            if choice == 1:
                books.addBook()
            elif choice == 2:
                books.BorrowBook()
            elif choice == 3:
                books.transactions()
            elif choice == 4:
                books.BookContent()
            elif choice == 5:
                books.ViewContent()
            elif choice == 6:
                books.ViewAvailableBooks()
            elif choice == 7:
                books.searchBook()
            elif choice == 8:
                books.removeBook()
            elif choice == 9:
                break
            else:
                print("Invalid Choice")

except (TypeError, ValueError):
    print("Invalid input")
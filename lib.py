import time

class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = True  

    def __str__(self):
        status = "Available" if self.is_available else "Checked Out"
        return f"'{self.title}' by {self.author} (ISBN: {self.isbn}) - [{status}]"


def get_non_empty_input(prompt):
    while True:
        user_input = input(prompt).strip()
        if user_input:
            return user_input
        else:
            print("Error: Input cannot be blank. Please try again.")


def print_menu():
    print("\n--- Library Book Inventory ---")
    print("1. Add a Book")
    print("2. View All Books")
    print("3. Search for a Book")
    print("4. Checkout Book")
    print("5. Return Book")
    print("6. Exit")
    print("------------------------------")


def find_book_index(inventory, search_term):
    search_term = search_term.lower()
    for index, book in enumerate(inventory):
        if search_term in book.title.lower():
            return index
    return -1


def find_all_books_by_title(inventory, search_term):
    search_term = search_term.lower()
    matching_indices = []
    for index, book in enumerate(inventory):
        if search_term in book.title.lower():
            matching_indices.append(index)
    return matching_indices


def select_book_from_matches(inventory, matching_indices):
    if len(matching_indices) == 1:
        return matching_indices[0]  
    
    if len(matching_indices) == 0:
        return -1  
    print("\nMultiple books found. Please select one:")
    for i, idx in enumerate(matching_indices, 1):
        print(f"{i}. {inventory[idx]} ")
    
    while True:
        try:
            choice = input(f"Enter your choice (1-{len(matching_indices)}) or 'c' to cancel: ")
            if choice.lower() == 'c':
                return -1
            choice_num = int(choice)
            if 1 <= choice_num <= len(matching_indices):
                return matching_indices[choice_num - 1]
            else:
                print(f"Invalid choice. Please enter a number between 1 and {len(matching_indices)}.")
        except ValueError:
            print("Invalid input. Please enter a number or 'c' to cancel.")


def checkout_book(inventory, term):
    start_time = time.perf_counter()
    matching_indices = find_all_books_by_title(inventory, term)
    idx = select_book_from_matches(inventory, matching_indices)
    
    if idx != -1:
        if inventory[idx].is_available:
            inventory[idx].is_available = False
            print(f"You have successfully checked out '{inventory[idx].title}' by {inventory[idx].author}.")
        else:
            print(f"Sorry, '{inventory[idx].title}' by {inventory[idx].author} is already checked out.")
    elif matching_indices:  
        print("Checkout cancelled.")
    else:
        print("Book not found.")
    end_time = time.perf_counter()
    elapsed_time = end_time - start_time
    elapsed_microseconds = elapsed_time * 1_000_000
    print(f"[Total checkout operation: {elapsed_time:.6f} seconds ({elapsed_microseconds:.2f} microseconds)]")


def return_book(inventory, term):
    start_time = time.perf_counter()
    matching_indices = find_all_books_by_title(inventory, term)
    idx = select_book_from_matches(inventory, matching_indices)
    
    if idx != -1:
        if not inventory[idx].is_available:
            inventory[idx].is_available = True
            print(f"Thank you for returning '{inventory[idx].title}' by {inventory[idx].author}.")
        else:
            print(f"'{inventory[idx].title}' by {inventory[idx].author} is already in the library.")
    elif matching_indices:  
        print("Return cancelled.")
    else:
        print("Book not found.")
    end_time = time.perf_counter()
    elapsed_time = end_time - start_time
    elapsed_microseconds = elapsed_time * 1_000_000
    print(f"[Total return operation: {elapsed_time:.6f} seconds ({elapsed_microseconds:.2f} microseconds)]")


def isbn_exists(inventory, isbn):
    for book in inventory:
        if book.isbn == isbn:
            return True
    return False


def main():

    inventory = []
    
    
    inventory.append(Book("Blood Meridian", "Cormac McCarthy", "12345"))
    inventory.append(Book("No Country for Old Men", "Cormac McCarthy", "67890"))

    while True:
        print_menu()
        choice = input("Enter your choice (1-6): ")

        
        if choice == '1':
            title = get_non_empty_input("Enter Title: ")
            author = get_non_empty_input("Enter Author: ")
            isbn = get_non_empty_input("Enter ISBN: ")
            
            start_time = time.perf_counter()
            if isbn_exists(inventory, isbn):
                print(f"Error: ISBN '{isbn}' already exists in the library.")
            else:
                new_book = Book(title, author, isbn)
                inventory.append(new_book)
                print("Book added successfully!")
            end_time = time.perf_counter()
            elapsed_time = end_time - start_time
            elapsed_microseconds = elapsed_time * 1_000_000
            print(f"[Total add book operation: {elapsed_time:.6f} seconds ({elapsed_microseconds:.2f} microseconds)]")

        elif choice == '2':
            start_time = time.perf_counter()
            if not inventory:
                print("The library is empty.")
            else:
                for book in inventory:
                    print(book)
            end_time = time.perf_counter()
            elapsed_time = end_time - start_time
            elapsed_microseconds = elapsed_time * 1_000_000
            print(f"[Total view books operation: {elapsed_time:.6f} seconds ({elapsed_microseconds:.2f} microseconds)]")

        elif choice == '3':
            term = get_non_empty_input("Enter title to search: ")
            start_time = time.perf_counter()
            matching_indices = find_all_books_by_title(inventory, term)
            if matching_indices:
                if len(matching_indices) == 1:
                    print("Match found:")
                    print(inventory[matching_indices[0]])
                else:
                    print(f"\nFound {len(matching_indices)} matching book(s):")
                    for idx in matching_indices:
                        print(inventory[idx])
            else:
                print("Book not found.")
            end_time = time.perf_counter()
            elapsed_time = end_time - start_time
            elapsed_microseconds = elapsed_time * 1_000_000
            print(f"[Total search operation: {elapsed_time:.6f} seconds ({elapsed_microseconds:.2f} microseconds)]")

        elif choice == '4': 
            term = get_non_empty_input("Enter title to checkout: ")
            checkout_book(inventory, term)

        elif choice == '5': 
            term = get_non_empty_input("Enter title to return: ")
            return_book(inventory, term)

        elif choice == '6':
            start_time = time.perf_counter()
            print("Exiting system. Goodbye!")
            end_time = time.perf_counter()
            elapsed_time = end_time - start_time
            elapsed_microseconds = elapsed_time * 1_000_000
            print(f"[Total exit operation: {elapsed_time:.6f} seconds ({elapsed_microseconds:.2f} microseconds)]")
            break
        
        else:
            print("Invalid input. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()
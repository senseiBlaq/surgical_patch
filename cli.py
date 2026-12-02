def show_menu():
    print(
    """
    ******************************************
    \tPress "c" to create a bank account
    \tPress "w" to withdraw money
    \tPress "d" to deposit money
    \tPress "t" to transfer
    \tPress "q" to quit
    ******************************************
    """
    )

def error_message():
    print("Invalid entry! Try again")

def get_option():
    show_menu()
    user_choice = input("Choose an option: ")
    return user_choice

def get_info(): # user input C
    first = input("Enter first name: ").capitalize()
    last = input("Enter last name: ").capitalize()

    return first, last

def get_amount () -> float:
    amount = float(input("Enter an amount: "))
    return amount

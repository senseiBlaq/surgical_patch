from engine.account import BankAccount
import cli as user


def create_account():
    first, last = user.get_info()
    amount = user.get_amount()
    return BankAccount(first, last, "00000419", amount)

def withdraw_money(account: BankAccount):
    amount = user.get_amount()
    account.withdraw(amount)
    print(f"New bank balance is {account.balance}")

def deposit_money(account: BankAccount):
    amount = user.get_amount()
    account.deposit(amount)
    print(f"New bank balance is {account.balance}")

def transfer_money(account: BankAccount):
    print("This is not currently unavailble ")





def run():
    account = None

    while True:
        option = user.get_option().strip().lower()

        try:
            if option == "c":
                account =create_account()
                print(account)
            elif option == "w" and account:
                withdraw_money(account)
            elif option == "d" and account:
                deposit_money(account)
            elif option == "t" and account:
                transfer_money(account)
            elif option == "q":
                print("Thank you for using our service")
                break
            else:
                # user.error_message()
                print("beans")
        except ValueError as e:
            print(f"Transaction error {e}")


if __name__ == "__main__":
    run()
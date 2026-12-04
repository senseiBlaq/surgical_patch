class BankAccount ():
    total_accounts = 0

    def __init__(self, first: str, last: str, account_num: str, balance: float ):
        self.account_name =  first + " " + last
        self.account_num = int(account_num)
        self.balance = balance
        self._increment() #increase the total number of account each time one is created
        self.validate_balance() #checks if initial deposit in not a negative number

   # description for the class
    def __str__(self) -> str:
        return f" Account Details \n {self.account_name} \n {self.account_num} \n £{self.balance}"


    def withdraw (self, amount):
        if amount > self.balance:
            raise ValueError ("Insuffient funds to complete transaction")
        if amount <= 0:
            raise ValueError("invalid amount, Try again ")
            self.balance = self.balance
        else:
            self.balance -= amount

    def deposit (self, amount):
        if amount <= 0:
            raise ValueError ("incorrect amount. Check and try again")
            self.balance = self.balance
        else:
            self.balance += amount

    def validate_balance (self) -> None:
        if self.balance < 0:
            raise ValueError ("inital balnce can notbe negative")


    @classmethod
    def _increment (cls) -> None:
        cls.total_accounts += 1

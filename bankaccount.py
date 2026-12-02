
class BankAccount:
    def __init__(self, acc_no, name, acc_type, balance):
        self.acc_no = acc_no
        self.name = name
        self.acc_type = acc_type
        self.balance = balance

    
    def deposit(self, amount):
        self.balance += amount
        print("Amount deposited:", amount)
        print("Current balance:", self.balance)

    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Amount withdrawn:", amount)
            print("Current balance:", self.balance)
        else:
            print("Insufficient balance!")

    
    def display(self):
        print("Account Number:", self.acc_no)
        print("Name:", self.name)
        print("Account Type:", self.acc_type)
        print("Balance:", self.balance)



acc = BankAccount(101, "Athul jo yohannan", "Savings", 5000)


acc.display()


acc.deposit(2000)


acc.withdraw(1000)

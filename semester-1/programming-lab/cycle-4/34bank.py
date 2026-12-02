class Bank:
    def __init__(self, acc_no, name, acc_type, balance):
        self.acc_no = acc_no
        self.name = name
        self.acc_type = acc_type
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Rs.", amount, "deposited successfully")
        print("Current Balance: Rs.", self.balance)
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Rs.", amount, "withdrawn successfully")
            print("Current Balance: Rs.", self.balance)
        else:
            print("Insufficient balance")
    def display(self):
        print("Account Number:", self.acc_no)
        print("Name:", self.name)
        print("Account Type:", self.acc_type)
        print("Balance:", self.balance)

acc_no = int(input("Enter account number:"))
name = input("Enter name:")
acc_type = input("Enter account type:")

a = Bank(acc_no, name, acc_type, 3000)

while True:
    print("---Menu---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Display Profile")
    print("4. Exit")
    choice = int(input("Enter your choice:"))
    if choice == 1:
        amount = float(input("Enter deposit amount:"))
        a.deposit(amount)
    elif choice == 2:
        amount = float(input("Enter withdrawal amount:"))
        a.withdraw(amount)
    elif choice == 3:
        a.display()
    elif choice == 4:
        print("Thank you! Exiting the program")
        break
    else:
        print("Invalid choice")
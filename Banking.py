from datetime import datetime

class Transaction:
    def __init__(self, transaction_id, amount, description, timestamp=None):
        if not isinstance(transaction_id, (int, str)):
            raise TypeError("transaction_id must be an integer or string.")
            
        if not isinstance(amount, (int, float)):
            raise TypeError("amount must be a number.")
        if amount == 0:
            raise ValueError("amount cannot be zero.")
        if not isinstance(description, str) or not description.strip():
            raise ValueError("description must be a non-empty string.")

        self.transaction_id = transaction_id
        self.amount = float(amount)
        self.description = description.strip()
        self.timestamp = timestamp or datetime.now()

    def __repr__(self):
        return (f"Transaction(transaction_id={self.transaction_id}, "
                f"amount={self.amount}, description='{self.description}')")                                            

    def __str__(self):
        return f"Transaction[{self.transaction_id}]: ${self.amount:.2f} - {self.description}"
class Account:
    
    def __init__(self, balance=0):
        self.balance = balance
        self.transactions = []
        print("Welcome to the Machine")

    def deposit(self):
        amount = float(input("Enter amount to deposit: "))
        self.balance += amount
        t = Transaction(len(self.transactions)+1, amount, "Deposit")
        self.transactions.append(t)
        print("\nAmount Deposited:", amount, t.timestamp)

  
    def withdrawal(self, amount):
        amount = float(input("Enter amount to withdraw: "))
        if amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            t = Transaction(len(self.transactions)+1, -amount, "Withdrawal")
            self.transactions.append(t)
            print("Withdrawn:", amount, t.timestamp)

    def display(self):
        print("Balance:", self.balance)
        if self.transactions:
            print("Last transaction at:", self.transactions[-1].timestamp)

    def run(self):
        while True:
            print("\n--- MENU ---")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.deposit()
            elif choice == "2":
                self.withdraw()
            elif choice == "3":
                self.display()
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Invalid choice.")

if __name__ == "__main__":
        acc = Account()
        acc.run()
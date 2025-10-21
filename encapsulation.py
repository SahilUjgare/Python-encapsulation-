class BankAccount:
    def __init__(self, account_holder, balance):
        # Public attribute
        self.account_holder = account_holder
        
        # Private attribute (cannot be accessed directly)
        self.__balance = balance

    # Public method to deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ₹{amount}. New balance: ₹{self.__balance}")
        else:
            print("Invalid deposit amount!")

    # Public method to withdraw money
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew ₹{amount}. Remaining balance: ₹{self.__balance}")
        else:
            print("Insufficient balance or invalid amount!")

    # Getter method for balance
    def get_balance(self):
        return self.__balance


# Example usage
if __name__ == "__main__":
    account = BankAccount("Sahil", 5000)
    
    account.deposit(2000)
    account.withdraw(1500)

    # Accessing private data via getter
    print(f"Current Balance: ₹{account.get_balance()}")


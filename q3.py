#Q3 -> OOP - Bank Account
class BankAccount:
    def __init__(self, acc_no, name, balance=0):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            return True
        else:
            print("NO sufficient balance")
            return False
    
    def get_balance(self):
        return self.balance
    
acc1 = BankAccount('1', 'Abhimanyu')
acc2 = BankAccount('2', 'Chauhan')
acc1.deposit(1000)
acc1.withdraw(200)
acc2.withdraw(100)
print(acc1.get_balance())
print(acc2.get_balance())
# Simple ATM System

balance = 5000
amount = int(input("Enter amount to withdraw:"))
if amount <= balance:
    balance = balance - amount
    print("Remaining Balance:",balance)
else:
    print("Insufficient Balance")
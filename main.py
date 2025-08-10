# Polymorphism in python

class Animal:
    def speak(self):
        print("Animal speaks.")

class Dog:
    def speak(self):  #overriding parent's method 
        print("Dog barks.")

class Cat:
    def speak(self):
        print("Cat meows.")

# polymorphism in action

animals = [Animal() , Dog() , Cat()]

for animal in animals:
    animal.speak()

#encapsulate in python

class BankAccount:

    def __init__(self,balance):
        self.__balance = balance   # private attribute 

    def deposit(self , amount):
        if amount > 0 :
            self.__balance += amount
            print(f"Deposited: {amount}")

        else:
            print("Invalid amount !")

    def withdraw(self , amount):
        if 0 < amount <= self.__balance :
            self.__balance -= amount
            print(f"Withdrawn amount: {amount}")

        else :
            print("Insufficient balance !")

    def get_balance(self): # getter method 
        return self.__balance 
    
# using encapsulation 

account = BankAccount(5000)

account.deposit(3000)
account.withdraw(1000)

print(f"Current balance: {account.get_balance()} ")

# trying to access private attribute directly (error)

print(account.__balance)


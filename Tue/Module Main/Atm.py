def check_balance(balance):
    print(f"Your Balance is {balance}")


def withdraw(balance, amount):
    if amount > balance:
        print("Insufficient Amount")
    else:
        balance -= amount
        print(f"Please Collect ₹{amount}")
        print(f"Remaining Balance ₹{balance}")
    return balance


def deposit(balance, amount):
    balance += amount
    print(f"${amount} deposited successfully")
    return balance


def atm_demo():
    balance = 5000
    check_balance(balance)

    balance = withdraw(balance, 2000)
    balance = deposit(balance, 1000)

    check_balance(balance)


if __name__ == "__main__":
    atm_demo()


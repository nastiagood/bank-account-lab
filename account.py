def withdraw(balance, amount):
    """Знімає кошти з рахунку та повертає новий баланс."""
    return balance - amount

if __name__ == "__main__":
    print(withdraw(1000, 200))

def withdraw(balance, amount):
    """Знімає кошти з рахунку з урахуванням комісії 1%."""
    fee = amount * 0.01
    return balance - (amount + fee)

if __name__ == "__main__":
    print(withdraw(1000, 200))

def withdraw(balance, amount):
    """Знімає кошти з рахунку з комісією 1% та округленням до копійок."""
    fee = round(amount * 0.01, 2)
    return round(balance - amount - fee, 2)

if __name__ == "__main__":
    print(withdraw(1000, 200))

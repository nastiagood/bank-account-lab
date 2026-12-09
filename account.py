def withdraw(balance, amount):
    """Знімає кошти з рахунку з перевіркою коректності суми."""
    if amount <= 0:
        raise ValueError("Сума зняття має бути більшою за нуль")
    return balance - amount

if __name__ == "__main__":
    print(withdraw(1000, 200))

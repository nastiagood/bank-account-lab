def withdraw(balance, amount):
    """Знімає кошти з рахунку з перевіркою суми та достатності балансу."""
    if amount <= 0:
        raise ValueError("Сума зняття має бути більшою за нуль")
    if amount > balance:
        raise ValueError("Недостатньо коштів на рахунку")
    return balance - amount

if __name__ == "__main__":
    print(withdraw(1000, 200))

def withdraw(balance, amount):
    """Знімає кошти з урахуванням комісії 1% та перевірки балансу."""
    if amount <= 0:
        raise ValueError("Сума зняття має бути більшою за нуль")
    fee = round(amount * 0.01, 2)
    total = round(amount + fee, 2)
    if total > balance:
        raise ValueError("Недостатньо коштів на рахунку з урахуванням комісії")
    return round(balance - total, 2)


if __name__ == "__main__":
    print(withdraw(1000, 200))
broken_syntax =

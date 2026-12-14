amount = 0

while amount < 50:
    print("Amount Due:", 50 - amount)
    coin = int(input("Insert Coin: "))

    if coin in [25, 10, 5]:
        amount += coin

print("Change Owed:", amount - 50)

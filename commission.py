name = input("Please tell me your name: ")
sales = int(input("Please, put your total month sales: "))

commission = round(sales * 13 / 100, 2)

print(f"Hello {name}, your commission this month are ${commission}")
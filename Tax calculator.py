
def tax_calculator(amount):
    if amount > 0 and amount<= 2000:
        return amount
    elif amount <= 4000:
        return amount * 0.15
    elif amount <= 7000:
        return amount * 0.20
    elif amount <= 10000:
        return amount * 0.25
    elif amount <= 14000:
        return amount * 0.30
    elif amount > 14000:
        return amount * 0.35

def main():
    print("****  welcome to the tax calculator!!!  ****")

    amount = float(input(" What is your monthly income ? "))

    Tax = tax_calculator(amount)
    net_income = amount - Tax

    print(f" The tax becomes: {Tax}")

    print(f" your net_income is {net_income} ")

    print(" Thank you using the calculator  ")

main()





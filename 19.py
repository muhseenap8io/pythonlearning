def main():

    income = float(input("Enter the annual income: "))

    if income <= 250000:
        tax = 0

    elif income <= 500000:
        tax = income * 5 / 100

    elif income <= 1000000:
        tax = income * 20 / 100

    elif income <= 5000000:
        tax = income * 30 / 100

    else:
        tax = income * 30 / 100

    print("Income tax amount = {:.2f}".format(tax))


main()
principle_entered = input("Enter the principal amount: ")
roi_entered = input("Enter the rate of interest (annual %): ")
years_entered = input("Enter the number of years: ")

# Validate input
principle = int(principle_entered) if principle_entered.isdigit() else None
roi = float(roi_entered) if roi_entered.replace('.', '', 1).isdigit() else None
years = int(years_entered) if years_entered.isdigit() else None

if principle is not None and roi is not None and years is not None and principle > 0 and roi > 0 and years > 0:

    # Monthly interest rate
    interest_per_month = roi / (12 * 100)

    months = years * 12

    # EMI formula
    emi = (principle * interest_per_month * (1 + interest_per_month) ** months) / ((1 + interest_per_month) ** months - 1)
    emi = round(emi, 2)

    balance = principle

    print("\n" + " " * 70)
    print(f"|{'Month':^10}|{'EMI':^12}|{'Interest':^12}|{'Principal':^12}|{'Balance':^12}|")
    print("-" * 70)

    total_emi = total_interest = total_principal = 0.0

    for month in range(1, months + 1):
        interest = round(balance * interest_per_month, 2)
        principal_paid = round(emi - interest, 2)
        balance = round(balance - principal_paid, 2)

        # Handle last month adjustment
        if balance < 0:
            principal_paid += balance
            emi = round(principal_paid + interest, 2)
            balance = 0.0

        total_emi += emi
        total_interest += interest
        total_principal += principal_paid

        print(f"|{month:^10}|{emi:^12.2f}|{interest:^12.2f}|{principal_paid:^12.2f}|{balance:^12.2f}|")

    print("-" * 70)
    print(f"|{'TOTAL':^10}|{total_emi:^12.2f}|{total_interest:^12.2f}|{total_principal:^12.2f}|{'':^12}|")
    print("-" * 70)

else:
    print("Invalid input. Please enter positive numeric values.")
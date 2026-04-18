def calculate_monthly_loan(P,Y,R):
    r = R / 100 /12
    n = Y*12
    monthly_payment = (P * r * ( 1 + r)** n) / ((1 +r) ** n - 1)
    return round(monthly_payment, 2)

principal_amount = float(input("Enter the principal amount: "))
years = float(input("Enter the number of years: "))
rate_of_interest = float(input("Enter the rate of interest: "))

monthly_payment = calculate_monthly_loan(principal_amount, years, rate_of_interest)
print(f"Monthy car loan payment is: {monthly_payment}")
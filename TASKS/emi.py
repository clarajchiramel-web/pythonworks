def emi(amount, tenure, rate):
    monthly_rate = rate / (12 * 100)
    months = tenure * 12
    
    emi_amount = (amount * monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)
    
    return emi_amount

amount = int(input("Enter loan amount: "))
tenure = int(input("Enter tenure (in years): "))
rate = float(input("Enter annual interest rate (%): "))

emi_value = emi(amount, tenure, rate)
print("Monthly EMI is:", round(emi_value, 2))

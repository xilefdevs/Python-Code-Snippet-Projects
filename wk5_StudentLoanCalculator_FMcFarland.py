#Felix McFarland
#Wk5_StudentLoanCalculator
#9/18/25
#Purpose calculate loan information



#function 1
def calculate_mos_pmt(principal, annualInterestRate, loanYears):
    monthIntRate = (annualInterestRate / 12);
    numPayments = (loanYears * 12)
    if monthIntRate == 0:
        return principal / numPayments
    else:
        monthPayment = (principal * monthIntRate * (1 + monthIntRate)**numPayments / (((1+monthIntRate)**numPayments)-1))
        return monthPayment

#function 2
def calculate_remaining_balance(principal, annualInterestRate, loanYears, paymentsMade):
    monthIntRate = (annualInterestRate / 12)
    if monthIntRate == 0:
        return principal * (1 - paymentsMade / numPayments)
    else:
        remaining_balance = principal * (
            ((1 + monthIntRate) ** numPayments - (1 + monthIntRate) ** paymentsMade) /
            ((1 + monthIntRate) ** numPayments - 1)
        )
        return remaining_balance



#Main            
principal = float(input("Enter the loan amount: $"))
annualInterestRate = float((input("Enter the annual interest rate:")))/100
loanYears = int((input("Enter the loan term in years:")))

mos_pmts = calculate_mos_pmt(principal, annualInterestRate, loanYears)
print("Your fixed monthly payment will be: $", round(mos_pmts, 2))

numPayments = (loanYears * 12)
totalPayment = round(mos_pmts * numPayments, 2)

totalInt = round(totalPayment - principal, 2);
    
print("Over the course of the loan, you will pay a total of: $", totalPayment)
print("The total interest paid will be: $", totalInt)

#Calculate remaining balance
paymentsMade = int(input("Enter the number of payments you have made to see your remaining balance:"))
if 0<=paymentsMade<=numPayments:
    remaining = calculate_remaining_balance(principal, annualInterestRate, loanYears, paymentsMade)
    print("After", paymentsMade, "payments your remaining balance is: $", round(remaining, 2))
else:
    print("The loan is already paid off.")


    

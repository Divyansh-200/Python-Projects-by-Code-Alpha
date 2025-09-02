#HardCoded stock prices
stock_prices = {
    "AAPL" : 180,
    "TSLA" : 250,
    "MSFT" : 320,
    "GOOG" : 140,
}

#Take User Input
print("Available stocks : ", "," .join(stock_prices.keys()))
num_stocks = int(input("How many different stocks do you want to enter? "))

total_investment = 0
investments_details = []

for i in range(num_stocks):
    stock_name = input(f"Enter stock name {i+1} : ").upper()
    
    if(stock_name not in stock_prices):
        print(f"{stock_name} not found in price list. Skipping...")
        continue
    
    quantity = int(input(f"Enter quantity for {stock_name} : "))
    cost = stock_prices[stock_name] * quantity
    total_investment += cost
    investments_details.append(f"{stock_name} : {quantity} $ {stock_prices[stock_name]} = ${cost}")

#Display total investment
print("\nInvestment Summary : ")
for detail in investments_details:
    print(detail)
print(f"Total Investment : ${total_investment}")

#Save to File
with open("investment_summary.txt", "w")as file:
    file.write("Investment Summary :\n")
    for detail in investments_details:
        file.write(detail + "\n")
    file.write(f"Total Investment : ${total_investment}\n")

print("\nSummary saved to investment_summary.txt")
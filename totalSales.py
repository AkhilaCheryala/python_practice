daily_sales = []
n = int(input("enter no of sales today: "))
for i in range(n):
    amount = int(input(f"sale{i+1}:"))
    daily_sales.append(amount)
    
total = sum(sale for sale in daily_sales if sale>=200)
print('total daily sales are:',total)
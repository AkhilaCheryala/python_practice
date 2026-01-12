prices =[499,2000,1500,200,8000]
max_price = prices[0]
for number in prices:
    if number >max_price:
        max_price =number
print('highest number is: ',max_price)
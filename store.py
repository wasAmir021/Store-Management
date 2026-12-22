products = [
    ["Laptop", 1200, 5],
    ["Mouse", 25, 30],
    ["Keyboard", 75, 12],
    ["Monitor", 300, 8],
    ["Headphone", 90, 20],
    ["Phone", 800, 4],
    ["Tablet", 450, 10],
    ["Camera", 600, 3]
]
# [name, price, stock]

totalstock = 0
Totalvalue = 0
maxprice = products[0]
minprice = products[0]

for i in products:
    print(f"name : {i[0]}")
    print(f"price : {i[1]}")
    print(f"stock : {i[2]}")
    print("----------------")
    totalstock += i[2]
    value = i[1]*i[2]
    Totalvalue += value
    if i[1] > maxprice[1]:
        maxprice = i
    elif i[1] < minprice[1]:
        minprice = i
print("-----------------------")
print(f"Total Inventories : {totalstock}")
print(f"Total Value : {Totalvalue}")
print(f"The cheapest product : {minprice[0]} \n price : {minprice[1]}")
print(f"The most expensive product : {maxprice[0]} \n price : {maxprice[1]}")
print("------------------------")
print()
print()
print()


for i in range(len(products)):
    products[i][1] = products[i][1] * 1.15

print(" ---------Final Report-------  ")

totalstock = len(products)
ftotalstock = 0
ftotalval = 0
maxpricee = products[0]
minpricee = products[0]
countlowstock = 0

for i in products:
    print(f"name : {i[0]}")
    print(f"price : {i[1]}")
    print(f"stock : {i[2]}")
    print("----------------")
    ftotalstock += i[2]
    value = i[1]*i[2]
    ftotalval += value
    if i[1] > maxpricee[1]:
        maxpricee = i
    if i[1] < minpricee[1]:
        minpricee = i
    if i[2] < 10:
        countlowstock += 1

print(f"Number of product types : {totalstock}")
print(f"Total Inventories : {ftotalstock}")
print(f"Total Value : {ftotalval}")
print(f"The cheapest product : {minpricee[0]} \n price : {minpricee[1]}")
print(f"The most expensive product : {maxpricee[0]} \n price : {maxpricee[1]}")
print(f"Number of low stock products : {countlowstock}")

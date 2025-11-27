budget=float(input(("enter the budget of the trip: ")))
distance=float(input("enter the distance : "))
mileage=float(input("enter the mileage: "))
price=float(input("enter the fuel price : "))

need= distance/mileage
cost= need*price

print("\n------Fuel summary------")
print (f"fuel needed : {need:.2f}")
print(f"the price of the trip: {cost:.2f}")

if cost>budget:
    print("you dont have enough money for the trip")
else :
    print("yooo have a safe journey on your trip")    



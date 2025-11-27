budget=10000
travel= float(input("enter the travel expense : "))
grocery=float(input("enter the grocery expense: "))
personal=float(input("enter the personal expense: "))
sum=travel+grocery+personal

print(f"The budgetc :{budget}")
print(f"The expense :{sum}")


 
if sum>budget:
    print("poor management ")
elif sum<budget:
    print("you're on right track")  
else:
    print("you've spent all your amount")    

if (budget-sum) >0 :
    print(f"the amount left : {budget-sum}")
else:
    print(f"you have overspent ,the amount overspent:{sum-budget} ")    


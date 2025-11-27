name=input("Enter student name: ")
maths=float(input("enter maths score :"))
science=float(input("enter science score :"))
social=float(input("enter social score :"))
english=float(input("enter english score :"))
hindi=float(input("enter hindi score :"))

total=maths+science+social+english+hindi

average=total/5

print(f"Total marks obtained by {name} {total}")
print(f"The average score obtained by {name} {average:.2f}")

if ( average>=90):
    print("The grade obtained is A+")
elif ( average >=80):
    print("The grade obtained is A ")
elif (average >=70):
    print("The grade obtained is B ")
elif (average >=60 ):
    print("The grade obtained is B+")
elif (average >=50):
    print("The grade obtained is C")
else:
    print("fail")

a=int(input("Enter the Mark of DBMS:"))
b=int(input("Enter the Mark of AI:"))
c=int(input("Enter the Mark of DAA:"))
d=int(input("Enter the Mark of PS:"))
e=int(input("Enter the Mark of CN:"))
sum=a+b+c+d+e;
average=sum/5;
print("The Mark of DBMS:",a)
print("The Mark of AI:",b)
print("The Mark of DAA:",c)
print("The Mark of PS:",d)
print("The Mark of CN:",e)
print("Total Marks:",sum)
print("The Average Mark:",average)
if(a>=50 and b>=50 and c>=50 and d>=50 and e>=50):
    result="pass"
    if average>=90:
        grade="O"
    elif average>=80:
        grade="A+"
    elif average>=70:
        grade="A"
    elif average>=60:
        grade="B+"
    elif average>=50:
        grade="B"
    elif average<=50:
        grade="C"
    else:
        grade="E"
else:
    result="Fail"
    grade="No grade"    
print("Result:",result)
print("Grade:",grade)

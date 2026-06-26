print("1:ADDITION")
print("2:SUBTRACTION")
print("3:MULTIPLICATION")
print("4:DIVISION")

Choose=input("Enter your choice no:")

a=int(input("Enter your first number:"))
b=int(input("Enter your second number:"))
#conditional statements if condition:statement 
  #                      elif condition:statement
  #                       else:statement

if Choose=='1':
   print(a,"+",b,"=",(a+b))
elif Choose=='2':
    print(a,"-",b,"=",(a-b))
elif Choose=='3':
   print(a,"*",b,"=",(a*b))
elif Choose=='4':
   if b==0:
    print("divide by zero error")
   else:
    print(a,"/",b,"=",(a/b))

else:
 print("invalid choose")
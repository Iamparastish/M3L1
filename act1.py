def add(P,Q):
    return P+Q
def subtrat(P,Q):
    return P-Q 
def multiply(P,Q):
    return P*Q
def divide (P,Q):
    return P/Q

print("Enter your choice:")
print("a.Add")
print("b.Subtrat")
print("c.Multiply")
print("d.Divide")

choice = input("Enter your choice (a/b/c/d)")
num1 = int(input("Enter the first number:"))
num2 = int(input("Enter the second number:"))

if choice == 'a':
    print(num1,"+",num2,"=",add(num1,num2))
elif choice == 'b':
    print(num1,"-",num2,"=",subtrat(num1,num2))
elif choice == 'c':
    print(num1,"*",num2,"=",multiply(num1,num2))
elif choice == 'd':
    print(num1,"/",num2,"=",divide(num1,num2))
else:
    print("your choice is invalid")
    

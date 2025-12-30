n=int(input("Enter a 3 digit number: "))
result=0
temp=n
while temp>0:
    digit=temp%10
    temp//=10
    result+=digit**3
if result==n:
    print(f"{n} is an Armstrong number.")
else:
    print("It is not an Armstrong number.")
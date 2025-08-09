number=int(input("enter no:"))

origina=number
reverse=0
while number>0:
    digit=number%10
    reverse=reverse*10+digit

    number=number//10
if origina==reverse:
    print("palindrome")
else:
    print("not palindrome")
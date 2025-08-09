nogreater=int(input("enter the number of greater"))
nosmaller=int(input("enter the number of smallest"))

while nosmaller:
    numberstore=nosmaller
    nosmaller=nogreater%nosmaller
    nogreater=numberstore

print("the gcd is ",nogreater)
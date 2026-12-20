from addition import addition
from subtraction import item
from multipliction import zarb
from division import division
from power import power

# numbera = int(input("Enter the first number"))
# numberb = int(input("Enter the second number"))
while True:
    print("-------------------")
    print("Calculator")
    print("1 = Addition")
    print("2 = Subtraction")
    print("3 = Multiplication")
    print("4 = Division")
    print("5 = Power")
    print("-------------------")
    UserChoice = int(input("Enter Your choice:"))
    if UserChoice in [1,2,3,4,5]:
        numbera = int(input("Enter the first number"))
        numberb = int(input("Enter the second number"))
        if UserChoice == 1:
            print(addition(numbera, numberb))
        elif UserChoice == 2 :
            item(numbera, numberb)
        elif UserChoice == 3 :
            zarb(numbera, numberb)
        elif UserChoice == 4 :
            division(numbera, numberb)
        elif UserChoice == 5 :
            power(numbera, numberb)              

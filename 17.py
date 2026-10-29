class Calculator:

    def addition(self,a,b):
        return a+b

    @staticmethod
    def subtraction(a,b):
        return a-b

    def multiplication(self,a,b):
        return a*b
    
    @staticmethod
    def division(a,b):
        return a/b

def main():
    calc = Calculator()

    print("Enter your option  1. add 2.sub 3.mult 4.div") 
    choice = int(input("Enter your choice" ))  

    a=int(input("Enter first number ")) 
    b=int(input("Enter the second number ")) 

    match choice:
        case 1: 
            c = calc.addition(a,b)
        case 2:c=calc.subtraction(a,b)
        case 3:c=calc.multiplication(a,b)
        case 4:c=calc.division(a,b)
        case _:
            print("invalid choice")
            return

    print("Result:", c) 


main()     
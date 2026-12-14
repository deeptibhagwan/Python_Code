import Arithmatic as AR

def main():
    Value1 = int(input("Enter first number"))
    Value2 = int(input("Enter Second number"))

    Ans = AR.Addition(Value1,Value2)
    print("Addition is :",Ans)

    Ans = AR.Subtraction(Value1,Value2)
    print("Subtraction is :",Ans)
    
if __name__ == "__main__":
    main()
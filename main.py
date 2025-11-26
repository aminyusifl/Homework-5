from calculator import addition,subtraction,division,multiplication

a=input("First: ").strip()
b=input("Second: ").strip()
Calculation=input("Calculation(+,-,*,/): ").strip()
try:

    a=float(a)
    b=float(b)
    if Calculation == "+":
        answer=addition(a,b)
    elif Calculation == "-":
        answer=subtraction(a,b)
    elif Calculation == "*":
        answer=multiplication(a,b)
    elif Calculation == "/":
        answer=division(a,b)
    print("answer:",answer)
except Exception:
    print("false")
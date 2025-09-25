print("In this program you can use the following operators:")
print("+  -  *  /  //  %  **  ==  !=  >  <  >=  <=  and  or  not  &  |  ^  ~  <<  >>  in  not in  is  is not")

try:
    a = input("\nEnter the first value: ")
    b = input("Enter the second value: ")
    op = input("Enter the operator: ")

    try:
        a_num = int(a)
    except:
        try:
            a_num = float(a)
        except:
            a_num = a

    try:
        b_num = int(b)
    except:
        try:
            b_num = float(b)
        except:
            b_num = b


    if op == "+":
        print("Result:", a_num + b_num)
    elif op == "-":
        print("Result:", a_num - b_num)
    elif op == "*":
        print("Result:", a_num * b_num)
    elif op == "/":
        print("Result:", a_num / b_num)
    elif op == "//":
        print("Result:", a_num // b_num)
    elif op == "%":
        print("Result:", a_num % b_num)
    elif op == "**":
        print("Result:", a_num ** b_num)

    
    elif op == "==":
        print("Result:", a_num == b_num)
    elif op == "!=":
        print("Result:", a_num != b_num)
    elif op == ">":
        print("Result:", a_num > b_num)
    elif op == "<":
        print("Result:", a_num < b_num)
    elif op == ">=":
        print("Result:", a_num >= b_num)
    elif op == "<=":
        print("Result:", a_num <= b_num)

    
    elif op == "and":
        print("Result:", bool(a_num) and bool(b_num))
    elif op == "or":
        print("Result:", bool(a_num) or bool(b_num))
    elif op == "not":
        print("Result:", not bool(a_num))

    
    elif op == "&":
        print("Result:", int(a_num) & int(b_num))
    elif op == "|":
        print("Result:", int(a_num) | int(b_num))
    elif op == "^":
        print("Result:", int(a_num) ^ int(b_num))
    elif op == "~":
        print("Result:", ~int(a_num))
    elif op == "<<":
        print("Result:", int(a_num) << int(b_num))
    elif op == ">>":
        print("Result:", int(a_num) >> int(b_num))

   
    elif op == "in":
        print("Result:", str(a_num) in str(b_num))
    elif op == "not in":
        print("Result:", str(a_num) not in str(b_num))

    
    elif op == "is":
        print("Result:", a_num is b_num)
    elif op == "is not":
        print("Result:", a_num is not b_num)

    else:
        print("Error: Unknown operator.")

except Exception as e:
    print("An error occurred:", e)
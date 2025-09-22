#Write a program to understand how the value error exception works?

try:
    x = int(input("Enter a number: "))
    y = int(input("Enter another number: "))

    if x + y > 10:
        print("Greater than ten.")
    else:
        print("Less than ten.")
except Exception as e:
    print("There is an error.", e)

finally:
    print("Hello")
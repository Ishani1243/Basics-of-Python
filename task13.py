# x = int(input("Enter the year: "))
# if x % 4 == 0 and x % 100 != 0 or x % 400 == 0:
#     print("Leap year")
# else:
#     print("Not a leap year")

#use the above or the below code

x = int(input("enter a number"))
if x %  4 == 0:
    if x % 100 == 0:
        if x % 400 == 0:
            print("yes")
        else:
            print("no")
    else:
        print("yes")
else:
    print("no")
# x = [4,5,3,3,5,6,7,4,6]
# for i in set(x):   # set is used to stop the repetition
#     if x.count(i) == 1:
#         print(i)
#
#
# # to extract alphabets
# st = "Apple3*is)a)@g00ood_t5hIN6g"
# for i in st:
#     if i.isalpha():
#         print(i, end=" ")


#the last 2 digits of the fibonaci number which searches
# def fibonacci(n):
#     if n < 2:
#         return n
#     else:
#         return fibonacci(n-1) + fibonacci(n-2)
# x = int(input("enter a number: "))
# y = fibonacci(x) % 100
# print(y)


#automorphic number
# x = int(input(" enter number: "))
# a = x*x
# len = len(str(x))
# if a%(10**len)==x:
#     print("THe number is automorphic")
# else:
#     print("THe number is not automorphic")


#amstrong number
# x = int(input(" Enter the number: "))
# sum = 0
# n = x
# while x != 0:
#     sum = sum + ((x%10)**3)
#     x = x//10
# if n == sum:
#     print("Armstrong")
# else:
#     print("Not a Armstrong")


#smallest among the list
# l = [12, 5, 34, 6, 3, 24,]



#largest palindrome and print length
x = ["dood", "cac", "took", "malayalam", "Zooooooyza", "LOOOOOOOOOOOL"]
max=0
for i in x:
    if i.lower()[::-1]==i.lower():
        l = len(i)
        if l>max:
            max = l
print(max)
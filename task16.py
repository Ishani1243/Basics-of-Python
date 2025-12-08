# st = "([{}])"
# stack = []
# dit = {"a":"apple", "b":"ball", "5": "five"}   # dit is dictionary
# print(dit)
# dit["a"] = "ant"
# dit["c"] = "cat" # it can add the c into the exciting dictionary
# print(dit)
# print(dit["a"])
# print(dit.get("d"))



x = "([{}])"
stack = []
mapping = { ")":"(", "]":"[","{":"}"}
flag =0
for i in x:
    if i in x:
        if i in "{[(":
            stack.append(i)
    else:
        if not stack or mapping[i] != stack[-1]:
            print("Invaild")
            flag =1
            break
        stack.pop()
if flag == 0:
    print("Valid")

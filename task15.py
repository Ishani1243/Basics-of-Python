# x =  [1,2,3,2,4,2]
# for i in set(x):
#     if x.count(i)>1:
#         print(i)

x = [1,2,3,2,4,3]
seen = set()
dupes = set()
for num in x:
    if num in seen:
        dupes.add(num)
    else:
        seen.add(num)
print(list(dupes) )
#Find union of two sets.

a = {1, 2, 3}
b = {3, 4, 5}
c = set()

for i in a:
    c.add(i)
for i in b:
    c.add(i)
print(c)        
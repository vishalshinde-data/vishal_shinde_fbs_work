#Find first non repeating character.

s = "swiss"

for ch in s:
    count = 0

    for x in s:
        if(ch == x):
            count = count+1
    if(count == 1):
        print(ch)
        break     #In this we add only break.

#Find all non repeating character.
s = "swiss"

for ch in s:
    count = 0

    for x in s:
        if(ch == x):
            count = count+1
    if(count == 1):
        print(ch)




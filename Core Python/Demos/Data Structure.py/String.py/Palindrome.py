str = input("Enter the string:")
rev = ""

for ch in str:
    rev = ch + rev
if (str == rev):
    print("Palindrome string.")
else:
    print("Not a Palindrome string..")        


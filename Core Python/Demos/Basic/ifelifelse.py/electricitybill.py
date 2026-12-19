#calculate electricity bill based on units.

units = int(input("Enter the light bill:"))

if(units <= 100):
    charges = 0
elif(units <= 200):
    charges = units * 0.10   
elif(units <= 300):
    charges = units * 0.20
else:
    charges = units * 0.30

# final_charges = 

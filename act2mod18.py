n=int(input("enter a number(try 5 or 12):"))
guess=input("left shift doubles it. guess:"+ str(n)+ " << 1 = ?")

input("not-flips every bit.press enter")
print("12=",bin(12)[2:])
print("NOT 12 =",~12 & 0xFF)

input("XOR - different bits give 1. press enter")
print("12^10 =",12^10)

input("left shift- multiplies by 2. press enter")
print("",n,">>1=",n>>1)
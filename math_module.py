import math
print("The floor and ceiling value of 23.56 are: "+ str(math.ceil(23.56)) + ' '+ str(math.floor(23.56)))

x=10
y=-15

print("the value of x after copying the sign from y is: " + str(math.copysign(x,y)))

print("The absolute value of -96 and 56 are: "+ str(math.fabs(-96)) + "  " + str(math.fabs(56)))

print ("The HCF of 24 and 56: "+ str(math.gcd(24,56)))
num=3.14659
rounded= round(num,2) #rounds number to 2 decimal places
print(rounded)
#Question 8

def find_lcm_hcf(a, b):
    num1=a
    num2=b

    while b>0:
        a,b = b,a%b

    hcf=a
    lcm=(num1 * num2) // hcf

    return lcm, hcf


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

lcm, hcf = find_lcm_hcf(a, b)

print("LCM:", lcm)
print("HCF:", hcf)

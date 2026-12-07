#Question 9

def hcf_recursive(a, b):
    if b==0:
        return a
    else:
        return hcf_recursive(b, a % b)


def lcm_hcf_recursive(a, b):
    hcf=hcf_recursive(a, b)
    lcm=(a * b)//hcf

    return lcm, hcf


a=int(input("Enter first number:"))
b=int(input("Enter second number:"))

lcm,hcf=lcm_hcf_recursive(a, b)

print("LCM:",lcm)
print("HCF:",hcf)

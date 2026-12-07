#Question 8
#To validate the email address entered by a student
 
"""Steps:
    Remove leading and trailing spaces
    Convert to lower case
    Should end with one of the following domains:
    - @snuchennai.edu.in
    - @snu.edu.in"""
 
email=input("Enter your student email:")
student_email=email
email=email.strip().lower()
 
if email.endswith("@snuchennai.edu.in") or email.endswith("@snu.edu.in"):
    print("Email validated. Thank you,", student_email)
else:
    print("Invalid email, cannot be validated")

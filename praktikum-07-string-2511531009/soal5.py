# Name  : Hamdi Sidqi Alifi
# NIM   : 2511531009
# Question 5
 
username = input("Username: ")
# Check the rules in a safe order and print the first rule that fails.
# Messages:
#   "Invalid: at least 5 characters"
    
if len(username) < 5:
    print("Invalid: at least 5 characters")
    
#   "Invalid: letters and digits only"
elif not username.isalnum():
    print("Invalid: letters and digits only")
    
#   "Invalid: must start with a letter"
elif not username[0].isalpha():
    print("Invalid: must start with a letter")
    
#   "Valid"
else:
    print("Valid")
    
print()

nim = input("NIM: ")

if len(nim) == 10 and nim.isdigit():
    print("Valid, intake year is 20" + nim[:2])
else:
    print("Invalid NIM")
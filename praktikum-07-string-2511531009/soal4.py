# Name  : Hamdi Sidqi Alifi
# NIM   : 2511531009
# Question 4

# phone = "081234567890"
# phone = "08123456789"
# phone = "081234567890"
# phone = "08123456789"
# phone = "0812345678"
# 08 + NIM
phone = "082511531009"
# masked = phone[:4] + "*" * 4 + phone[-4:]
masked = phone[:4] + "*" * (len(phone) - 7) + phone[-3:]

print(masked)
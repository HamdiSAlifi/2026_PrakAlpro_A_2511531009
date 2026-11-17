# Name  : Hamdi Sidqi Alifi
# NIM   : 2511531009
# Question 3

# text = "Informatika"

# # print(text[11])
# print(text[10])

# # print(text.upper)
# print(text.upper())

# print(text[0:20])

# text = "Algoritma dan Pemrograman"
text = "Hamdi Sidqi Alifi"
count = 0
for char in text:
    # if char in "aiueo":
    if char in "aiueoAIUEO":
        # count = 1
        count += 1
print("Vowels:", count)
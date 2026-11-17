# Name  : Hamdi Sidqi Alifi
# NIM   : 2511531009
# Bonus

sentence = input("Masukkan kalimat: ")
cleaned = ""
for char in sentence.lower():
    if char != " ":
        cleaned += char

reversed_str = cleaned[::-1]

if cleaned == reversed_str:
    print("Palindrome")
else:
    print("Not a palindrome")
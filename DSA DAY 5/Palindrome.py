s = "A man, a plan, a canal: Panama"
string = ""

for i in range(len(s)):

    if s[i].isalpha():
        string = string + s[i].lower()

reverse = ""

for i in range(len(string) - 1, -1, -1):
    reverse = reverse + string[i]

if string == reverse:
    print("Palindrome")

else:
    print("Not Palindrome")
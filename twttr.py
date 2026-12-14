text = input("Input: ")

shortened = ""

for char in text:
    if char.lower() not in "aeiou":
        shortened += char

print("Output:", shortened)

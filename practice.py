text = input("Input: ")
new = ""
for i in range(len(text) - 1, -1, -1):
    new = new + text[i]

print(new)
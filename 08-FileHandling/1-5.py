with open('countries.txt', 'r') as file:
    content = file.read()
    content = content.split('\n')

j = 1
for i in content:
    print(f"{j}. {i}. ")
    j += 1
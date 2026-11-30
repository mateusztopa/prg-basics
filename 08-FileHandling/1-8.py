with open('pets.txt', 'r') as file:
    content = file.read()
    listed_content = content.splitlines()
    listed_listed_content = content.split()
counter = 0
for list in listed_listed_content:
    print(list)
    counter += 1
print(counter)
shop = {
'Laptop': 15,
'Desktop PC': 10,
'Monitor': 25,
'Keyboard': 50,
'Mouse': 60,
'External Hard Drive': 30,
'Printer': 12,
'Router': 20,
'USB Flash Drive': 100,
'Graphics Card': 8
}
total_value = 0
for key, value in shop.items():
    print(f'{key} : {value}')
    total_value += value
print(f"total value; {total_value}")
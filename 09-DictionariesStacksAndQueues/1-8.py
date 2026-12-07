price_list = {
   'T-shirt': 19.99,
   'Jeans': 49.99,
   'Jacket': 89.99,
   'Sneakers': 59.99,
   'Hat': 15.99
}
print("before")
total_value = 0
total_value_discount = 0
for key, value in price_list.items():
    print(f"{key} : {value}")
    total_value += value
print("after")
for key, value in price_list.items():
    value = value * 0.9
    print(f"{key} : {round(value,2)}")
    total_value_discount += value
print('after ddsicc value', total_value_discount)
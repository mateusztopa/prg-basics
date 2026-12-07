person = {
   "name": "Marek",
   "surname": "Banach",
   "age": 25,
   "hobby": ["swimming","excursions"],
   "married": True,
   "phone":{"landline":"123444321","mobile":"777888999"}
}

print(person["name"])
print(person["hobby"])
for key, value in person.items():
    print(f"{key} : {value}")
person["surname"] = 'Nowak'
print(person["surname"])
person['gender'] = 'male'
person['hobby'].append('bieganie')
print(person["hobby"])
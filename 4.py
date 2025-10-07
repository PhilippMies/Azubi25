pets = {"Adam": {"type": "cat", "age": 2, "is_female": False, "owner": None}, "Lilly": {"type": "dog", "age": 4, "is_female": True, "owner": "Mr. A"}}

dog_names = []

for pet_name in pets.keys():
    print(pet_name)
    dog_names.append(pet_name)


print(dog_names)
students = [
    {"firstName": "Yigithan", "lastName": "Zeybel", "age": 25, "gender": "male"},
    {"firstName": "Vatroslav", "lastName": "Zapletal", "age": 33, "gender": "male"},
    {"firstName": "Fabian", "lastName": "Schmölz", "age": 16, "gender": "male"},
    {"firstName": "Michel", "lastName": "Wiesmann", "age": 16, "gender": "male"},
    {"firstName": "Florian", "LastName": "Haslach", "age": 16, "gender": "male"},
    {"firstName": "Sascha", "lastName": "Rayner", "age": 18, "gender": "male"},
    {"firstName": "Tim", "lastName": "Fröhlich", "age": 17, "gender": "male"},
    {"firstName": "Moritz", "lastName": "Mummert", "age": 16, "gender": "male"},
    {"firstName": "Fabian", "lastName": "Reich", "age": 24, "gender": "male"},
    {"firstName": "Luis", "lastName": "Gaa", "age": 16, "gender": "male"},
    {"firstName": "Filip", "lastName": "Dobras", "age": 24, "gender": "male"},
    {"firstName": "Eva", "lastName": "Abele", "age": 72, "gender": "female"},
]


i = students

for i in students:
    print("Hallo", i.get("firstName"), i.get("lastName"), "!")
places = []
for i in range(0,6):
    name = input(f"ENTER THE NAME OF THE PLACES: {i} ")
    places.append(name)
print(f"PLACES STORED IN THE LIST: {places}")
result = ",".join(j.upper()for j in places)
print(result) 
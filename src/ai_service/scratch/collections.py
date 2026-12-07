cities: list[str] = ["Kochi", "Trivandrum", "Kozhikode", "Thrissur", "Kollam"]

print ("Original Cities : ", cities)

cities.append("Kannur")
print ("After add Cities : ", cities)

cities.remove("Kochi")
print ("After remove Cities : ", cities)

print("First 3 : ",cities[:3])

print("-" * 40)

apps: dict[str,int] = {
    "Whatsapp" : 5000000,
    "Instagram" : 30000,
    "X" : 10000,
}

print("App Downloads")
for app, downloads in apps.items():
    print (f"{app} : {downloads} downloads")

print("-" * 40)

numbers_with_duplicates: list[int] = [1, 2, 3, 2, 4, 1, 5, 3, 6]
unique_number : set[int] = set(numbers_with_duplicates)
print ("Unique numbers :",unique_number)

print("-" * 40)

even_squares : list[int] = [n**2 for n in range(1,21) if n%2 == 0]
print("Squares of even numbers (1-20):", even_squares)
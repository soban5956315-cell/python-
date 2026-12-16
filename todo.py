tasks = []

print("Meri To-Do List")

while True:
    kaam = input("Apna kaam likho (rukne ke liye 'bas' likho): ")
    if kaam == "bas":
        break
    tasks.append(kaam)

print("Tumhare kaam:")
for task in tasks:
    print("- " + task)

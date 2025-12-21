suma = 0

with open("numbers.txt", "r", encoding="utf-8") as file:
    for line in file:
        if line.strip():
            number = int(line.strip())
            suma += number
            
print("Suma liczb:", suma)
# Zapytaj użytkownika o nazwisko

name = input("What is your name?: ")

# Zapytaj użytkownika o wiek

age = input("Jaki masz wiek?: ")

# Zapytaj użytkownika o miasto
city = input("W jakim miescie mieszkasz?: ")

# Zapytaj użytkownika o jego zainteresowania
interest = input("Jakie masz zainteresowania?: ")

# Utwórz tekst wyjściowy za pomocą formatowania ciągów

string = "Hi {}, you are {} years old. You live in {} and you love {}!"

output = string.format(name,age,city,interest)

# Wydrukuj tekst wyjściowy
print(output)

What is your name?:  Mario
Jaki masz wiek?:  92
W jakim miescie mieszkasz?:  Los Santos
Jakie masz zainteresowania?:  NBA
Hi Mario, you are 92 years old. You live in Los Santos and you love NBA!
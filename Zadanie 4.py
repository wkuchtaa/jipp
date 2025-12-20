# Użyj modułu random
import random

# Stwórz listę "questions" składającą się z 3 pytań, które często zadają dzieci

questions = ["Why is the sky blue?\n","Why is the sun round?\n","Where are all the dinosaurs?\n"]

# Wybierz losowe pytanie z danej listy za pomocą instrukcji warunkowej
x = random.randint(0,2)
if x == 0:
    question = questions[0]
elif x == 1:
    question = questions[1]
elif x == 2:
    question = questions[2]

# Zadaj wybrane pytanie za pomocą funkcji input()
# Pytania muszą zachować jednolite formatowanie
# Aby to uzyskać, przekonwertuje wszystkie odpowiedzi na małe litery i usuń wszelkie nadmiarowe spacje

answer = input(question).strip().lower()

# Poczekaj do czasu, aż użytkownik wprowadzi hasło „To wszystko”
while(answer!="To wszystko"):
    answer = input(question).strip()

    
# Wyświetl wiadomość
print("koniec")

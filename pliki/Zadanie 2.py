word_count = 0

with open("story.txt", "r", encoding="utf-8") as file:
    for line in file:
        if line.strip():
            words = line.split()
            word_count += len(words)

print("Liczba słów:", word_count)
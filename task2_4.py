text = input("Введите строку: ").lower()
words = text.split()

counts = {}
for word in words:
    counts[word] = words.count(word)

for word, count in counts.items():
    print(f"{word}: {count}")

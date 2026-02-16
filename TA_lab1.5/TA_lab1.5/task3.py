text = r"Paths: /home/user/docs and C:\Users\."
text = text.lower()

import string
for ch in string.punctuation:
    text = text.replace(ch, " ")
text = text.split()
print(text)

print("Множина унікальних слів:")
unique_words = set(text)
print(unique_words)

print("Кортеж слів, відсортований за довжиною")
sorted_words = sorted(unique_words, key=len)
sorted_tuple = tuple(sorted_words)
print(sorted_tuple)

print("Словник частот появи слів")
word_freq = {}
for word in text:
    if word in word_freq:
        word_freq[word] += 1
    else:
        word_freq[word] = 1
print(word_freq)

print("Виводимо статистику")

print("Скільки слів:" , len(text))
print("Скільки унікальних слів:" , len(unique_words))

top = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:5]
print("Топ 5 найпоширеніших слів:", top)


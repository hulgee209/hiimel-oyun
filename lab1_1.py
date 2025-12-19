from collections import Counter

def ngrams(seq, n):
    return [tuple(seq[i:i+n]) for i in range(len(seq) - n + 1)]

def most_common_ngram(seq, n):
    c = Counter(ngrams(seq, n))
    if not c:
        return None, 0, c
    item, freq = c.most_common(1)[0]
    return item, freq, c

# -------------------------------
# Жишээ өгөгдөл (өдөр тутмын байршил/үйлдэл)
# -------------------------------
day_1 = ['home', 'school', 'restaurant', 'home']
day_2 = ['home', 'school', 'restaurant', 'home']
days = day_1 + day_2

# 1) Хамгийн түгээмэл 1 үйлдэл (1-gram)
one, f1, c1 = most_common_ngram(days, 1)

# 2) Хамгийн түгээмэл дараалласан 2 үйлдэл (2-gram)
two, f2, c2 = most_common_ngram(days, 2)

# 3) Хамгийн түгээмэл дараалласан 3 үйлдэл (3-gram)
three, f3, c3 = most_common_ngram(days, 3)

print("=== DATA ===")
print("days =", days)

print("\n=== 1-gram (Нэг үйлдэл) ===")
print("Бүх давтамж:", Counter(days))
print("Хамгийн түгээмэл:", one[0], "| Давтамж:", f1)

print("\n=== 2-gram (Дараалласан 2) ===")
print("Хамгийн түгээмэл:", " -> ".join(two), "| Давтамж:", f2)

print("\n=== 3-gram (Дараалласан 3) ===")
print("Хамгийн түгээмэл:", " -> ".join(three), "| Давтамж:", f3)

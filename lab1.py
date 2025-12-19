from collections import Counter

# -------------------------------
# Оюутны өдөр тутмын үйлдлийн өгөгдөл
# -------------------------------
day_1 = ['home', 'school', 'restaurant', 'home']
day_2 = ['home', 'school', 'library', 'school', 'home']
day_3 = ['home', 'school', 'restaurant', 'school', 'home']

days = day_1 + day_2 + day_3

print("Нийт өгөгдөл:", days)
print("-" * 40)

# -------------------------------
# 1. Хамгийн түгээмэл 1 үйлдэл
# -------------------------------
count_1 = Counter(days)
most_common_1 = count_1.most_common(1)

print("1 үйлдлийн давтамж:")
for k, v in count_1.items():
    print(f"{k} : {v}")
print("Хамгийн түгээмэл 1 үйлдэл:", most_common_1)
print("-" * 40)

# -------------------------------
# 2. Хамгийн түгээмэл 2 дараалсан үйлдэл
# -------------------------------
pairs = [(days[i], days[i+1]) for i in range(len(days)-1)]
count_2 = Counter(pairs)
most_common_2 = count_2.most_common(1)

print("2 дараалсан үйлдлийн давтамж:")
for k, v in count_2.items():
    print(f"{k} : {v}")
print("Хамгийн түгээмэл 2 дараалсан үйлдэл:", most_common_2)
print("-" * 40)

# -------------------------------
# 3. Хамгийн түгээмэл 3 дараалсан үйлдэл
# -------------------------------
triples = [(days[i], days[i+1], days[i+2]) for i in range(len(days)-2)]
count_3 = Counter(triples)
most_common_3 = count_3.most_common(1)

print("3 дараалсан үйлдлийн давтамж:")
for k, v in count_3.items():
    print(f"{k} : {v}")
print("Хамгийн түгээмэл 3 дараалсан үйлдэл:", most_common_3)
print("-" * 40)

# 1.Сызықтық іздеу
numbers = [12, 25, 8, 45, 30]
target = 45
found = False
for i in range(len(numbers)):
    if numbers[i] == target:
        print("Linear Search: Сан табылды, индексі =", i)
        found = True
        break
if not found:
    print("Linear Search: Сан табылмады")
print("---------------------")
# 2. Binary Search (Бинарлық іздеу)
numbers = [5, 10, 15, 20, 25, 30, 35]
target = 25
left = 0
right = len(numbers) - 1
found = False
while left <= right:
    middle = (left + right) // 2
    if numbers[middle] == target:
        print("Binary Search: Сан табылды, индексі =", middle)
        found = True
        break
    elif numbers[middle] < target:
        left = middle + 1
    else:
        right = middle - 1
if not found:
    print("Binary Search: Сан табылмады")
print("---------------------")
# 3. Палиндромды тексеру
word = input("Сөз енгізіңіз: ")
if word == word[::-1]:
    print("Бұл палиндром")
else:
    print("Бұл палиндром емес")
print("---------------------")
 # 4-ден 10-ға дейінгі сандардың қосындысы
total = 0
for i in range(1, 11):
    total += i
print("1-ден 10-ға дейінгі сандар қосындысы =", total)
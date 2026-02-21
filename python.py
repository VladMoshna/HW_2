# zavd 1
numbers = []
text = input()
temp = text.split()

for i in temp:
    numbers.append(int(i))

N = int(input())

result = []

for i in range(len(numbers) - N, len(numbers)):
    result.append(numbers[i])

for i in range(0, len(numbers) - N):
    result.append(numbers[i])

print(result)


# zavd 2
import random

list1 = []
list2 = []

for i in range(5):
    list1.append(random.randint(1, 10))
    list2.append(random.randint(1, 10))

print(list1)
print(list2)

third1 = []

for i in list1:
    third1.append(i)

for i in list2:
    third1.append(i)

print(third1)

third2 = []

for i in third1:
    if i not in third2:
        third2.append(i)

print(third2)

third3 = []

for i in list1:
    if i in list2 and i not in third3:
        third3.append(i)

print(third3)

third4 = []

for i in list1:
    if i not in list2:
        third4.append(i)

for i in list2:
    if i not in list1:
        third4.append(i)

print(third4)

third5 = []

min1 = list1[0]
max1 = list1[0]

for i in list1:
    if i < min1:
        min1 = i
    if i > max1:
        max1 = i

min2 = list2[0]
max2 = list2[0]

for i in list2:
    if i < min2:
        min2 = i
    if i > max2:
        max2 = i

third5.append(min1)
third5.append(max1)
third5.append(min2)
third5.append(max2)

print(third5)
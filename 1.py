import csv
import time

data = []
with open('name_gender_dataset.csv', 'r', encoding='utf-8-sig') as file:
    reader = csv.DictReader(file, delimiter=';')
    for row in reader:
        data.append(row)

target = "David"


start = time.time()
index_lin = -1
for i in range(len(data)):
    if data[i]['Name'].lower() == target.lower():
        index_lin = i
        break
end = time.time()
linear_time = end - start

print("=== Лінійний пошук ===")
if index_lin != -1:
    print("Ім'я знайдено:", data[index_lin]['Name'], "-", data[index_lin]['Gender'])
else:
    print("Ім'я не знайдено")
print(f"Час виконання: {linear_time:.6f} секунд")
print("Складність: O(n)")


data.sort(key=lambda x: x['Name'].lower())


start = time.time()
left = 0
right = len(data) - 1
index_bin = -1
while left <= right:
    mid = (left + right) // 2
    if data[mid]['Name'].lower() == target.lower():
        index_bin = mid
        break
    elif data[mid]['Name'].lower() < target.lower():
        left = mid + 1
    else:
        right = mid - 1
end = time.time()
binary_time = end - start

print("\n=== Бінарний пошук ===")
if index_bin != -1:
    print("Ім'я знайдено:", data[index_bin]['Name'], "-", data[index_bin]['Gender'])
else:
    print("Ім'я не знайдено")
print(f"Час виконання: {binary_time:.6f} секунд")
print("Складність: O(log n)")

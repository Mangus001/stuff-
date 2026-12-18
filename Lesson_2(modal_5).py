import csv

with open('titanic.csv', mode='r', encoding='utf-8') as file:
    reader = list(csv.reader(file))
    header = reader[0]  
    print(f"Исходное количество строк (включая заголовок): {len(reader)}")

new_rows = [
    ['9991', '1', '1', 'Ivanov, Mr. Ivan', 'male', '30', '0', '0', 'PC 12345', '50.0', 'C85', 'S'],
    ['9992', '0', '3', 'Petrova, Miss. Anna', 'female', '22', '1', '0', 'A/5 54321', '7.25', '', 'S'],
    ['9993', '1', '2', 'Sidorov, Mr. Petr', 'male', '45', '0', '0', '248738', '13.0', '', 'C']
]

file = open('titanic.csv', mode='a', newline='', encoding='utf-8')
writer = csv.writer(file)
writer.writerows(new_rows)
file.close() 

with open('titanic.csv', mode='r', encoding='utf-8') as file:
    updated_data = list(csv.reader(file))
    print(f"Новое количество строк: {len(updated_data)}\n")

    found_rows = [row for row in updated_data if row and row[0] in ('9991', '9992', '9993')]
    
    print("Найденные записанные строки:")
    for row in found_rows:
        print(row)

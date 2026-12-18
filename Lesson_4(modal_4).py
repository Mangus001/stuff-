group_a = {"Иван", "Мария", "Алексей", "Елена", "Дмитрий"}
group_b = {"Елена", "Дмитрий", "Ольга", "Сергей", "Анна"}

intersection_list = list(group_a & group_b)

union_list = list(group_a | group_b)

print("Пересечение (список):", intersection_list)
print("Объединение (список):", union_list)

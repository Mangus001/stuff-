students = [
    "Ivan", "Anna", "Petr", "Elena", "Dmitry",
    "Olga", "Alexey", "Maria", "Sergey", "Natalia"
]

first_student = students[0]
print("Первый студент:", first_student)

last_student = students[-1]
print("Последний студент:", last_student)

penultimate_student = students[-2]
has_a = 'a' in penultimate_student
print(f"Есть ли латинская 'a' в имени '{penultimate_student}':", has_a)

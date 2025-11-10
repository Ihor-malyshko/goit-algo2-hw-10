class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects
        self.assigned_subjects = []

def create_schedule(subjects, teachers):
    remaining = subjects.copy()
    selected = []
    
    while remaining:
        available = [t for t in teachers if t not in selected]
        
        best = None
        for teacher in available:
            coverage = len(teacher.can_teach_subjects & remaining)
            if coverage == 0:
                continue
                
            if not best or coverage > len(best.can_teach_subjects & remaining) or \
               (coverage == len(best.can_teach_subjects & remaining) and teacher.age < best.age):
                best = teacher
        
        if not best:
            return None
        
        selected.append(best)
        covered = best.can_teach_subjects & remaining
        best.assigned_subjects = list(covered)
        remaining -= covered
    
    return selected
  
  
def print_schedule(schedule):
    # Виведення розкладу
    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
        
        
def teachers_without_subject(teachers, subject):
    teachers2 = []
    for teacher in teachers:
        new_teacher = Teacher(
            teacher.first_name,
            teacher.last_name,
            teacher.age,
            teacher.email,
            teacher.can_teach_subjects - {subject}
        )
        teachers2.append(new_teacher)
    return teachers2

if __name__ == '__main__':
    # Множина предметів
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}
    
    # Створення списку викладачів
    teachers = [
        Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com', {'Математика', 'Фізика'}),
        Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com', {'Хімія'}),
        Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com', {'Інформатика', 'Математика'}),
        Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', {'Біологія', 'Хімія'}),
        Teacher('Дмитро', 'Бондаренко', 35, 'd.bondarenko@example.com', {'Фізика', 'Інформатика'}),
        Teacher('Олена', 'Гриценко', 42, 'o.grytsenko@example.com', {'Біологія'})
    ]
    
    # видалити {назва_предмета} з усіх викладачів
    name = 'Біологія'
    teachers2 = teachers_without_subject(teachers, name)

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)
    schedule2 = create_schedule(subjects, teachers2)
    
    print_schedule(schedule)
    
    print(50*"-")
    print(f"розклад неможливо покрити бо нема: {name}")
    print_schedule(schedule2)


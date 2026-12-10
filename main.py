"""Demonstrate every class and method from the OOP homework."""

from models import (
    Lecturer,
    Mentor,
    Reviewer,
    Student,
    average_homework_grade,
    average_lecture_grade,
)


def main():
    """Create two objects per class and demonstrate interaction."""
    first_mentor = Mentor('Андрей', 'Иванов')
    second_mentor = Mentor('Елена', 'Смирнова')
    first_lecturer = Lecturer('Иван', 'Петров')
    second_lecturer = Lecturer('Мария', 'Соколова')
    first_reviewer = Reviewer('Пётр', 'Волков')
    second_reviewer = Reviewer('Анна', 'Орлова')
    first_student = Student('Ольга', 'Алёхина', 'Ж')
    second_student = Student('Алексей', 'Морозов', 'М')

    print('Проверка наследования:')
    print(isinstance(first_lecturer, Mentor))
    print(isinstance(first_reviewer, Mentor))
    print(first_lecturer.courses_attached)
    print(first_reviewer.courses_attached)

    students = [first_student, second_student]
    lecturers = [first_lecturer, second_lecturer]
    reviewers = [first_reviewer, second_reviewer]
    for student in students:
        student.courses_in_progress += ['Python', 'Git']
        student.finished_courses.append('Введение в программирование')
    for mentor in lecturers + reviewers:
        mentor.courses_attached += ['Python', 'Git']

    first_reviewer.rate_hw(first_student, 'Python', 10)
    second_reviewer.rate_hw(first_student, 'Git', 9)
    first_reviewer.rate_hw(second_student, 'Python', 8)
    second_reviewer.rate_hw(second_student, 'Git', 7)
    first_student.rate_lecture(first_lecturer, 'Python', 10)
    second_student.rate_lecture(first_lecturer, 'Git', 9)
    first_student.rate_lecture(second_lecturer, 'Python', 8)
    second_student.rate_lecture(second_lecturer, 'Git', 9)

    print('\nУчастники:')
    participants = [first_mentor, second_mentor] + reviewers
    participants += lecturers + students
    for person in participants:
        print(person)
        print()

    print('Сравнение студентов (>, <, ==):')
    print(first_student > second_student)
    print(first_student < second_student)
    print(first_student == second_student)
    print('Сравнение лекторов (>, <, ==):')
    print(first_lecturer > second_lecturer)
    print(first_lecturer < second_lecturer)
    print(first_lecturer == second_lecturer)

    print('\nСредняя оценка за ДЗ по Python:')
    print(average_homework_grade(students, 'Python'))
    print('Средняя оценка за лекции по Python:')
    print(average_lecture_grade(lecturers, 'Python'))

    print('\nНедопустимые оценки и несовпадающие курсы:')
    print(first_student.rate_lecture(first_reviewer, 'Python', 6))
    print(first_student.rate_lecture(first_lecturer, 'Java', 8))
    print(first_reviewer.rate_hw(first_student, 'Python', 11))


if __name__ == '__main__':
    main()

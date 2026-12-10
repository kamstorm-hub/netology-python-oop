"""Классы участников учебной группы."""


class Student:
    """Студент и его оценки за домашние задания."""

    def __init__(self, name, surname, gender):
        """Создать студента."""
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        """Выставить лектору оценку за лекцию."""
        if (
            not isinstance(lecturer, Lecturer)
            or course not in self.courses_in_progress
            or course not in lecturer.courses_attached
            or type(grade) is not int
            or not 1 <= grade <= 10
        ):
            return 'Ошибка'

        if course not in lecturer.grades:
            lecturer.grades[course] = []
        lecturer.grades[course].append(grade)
        return None

    def average_grade(self):
        """Вернуть среднюю оценку за домашние задания."""
        total = 0
        count = 0
        for course_grades in self.grades.values():
            total += sum(course_grades)
            count += len(course_grades)
        if count == 0:
            return 0
        return total / count

    def __str__(self):
        """Вернуть информацию о студенте."""
        courses = ', '.join(self.courses_in_progress)
        finished = ', '.join(self.finished_courses)
        return (
            f'Имя: {self.name}\n'
            f'Фамилия: {self.surname}\n'
            f'Средняя оценка за домашние задания: {self.average_grade()}\n'
            f'Курсы в процессе изучения: {courses}\n'
            f'Завершенные курсы: {finished}'
        )

    def __lt__(self, other):
        """Сравнить средние оценки студентов."""
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __gt__(self, other):
        """Сравнить средние оценки студентов."""
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() > other.average_grade()

    def __eq__(self, other):
        """Проверить равенство средних оценок студентов."""
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() == other.average_grade()


class Mentor:
    """Общие данные преподавателя."""

    def __init__(self, name, surname):
        """Создать преподавателя."""
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        """Вернуть имя и фамилию."""
        return f'Имя: {self.name}\nФамилия: {self.surname}'


class Lecturer(Mentor):
    """Лектор, которому студенты ставят оценки."""

    def __init__(self, name, surname):
        """Создать лектора."""
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        """Вернуть среднюю оценку за лекции."""
        total = 0
        count = 0
        for course_grades in self.grades.values():
            total += sum(course_grades)
            count += len(course_grades)
        if count == 0:
            return 0
        return total / count

    def __str__(self):
        """Вернуть информацию о лекторе."""
        return (
            f'{super().__str__()}\n'
            f'Средняя оценка за лекции: {self.average_grade()}'
        )

    def __lt__(self, other):
        """Сравнить средние оценки лекторов."""
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __gt__(self, other):
        """Сравнить средние оценки лекторов."""
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() > other.average_grade()

    def __eq__(self, other):
        """Проверить равенство средних оценок лекторов."""
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() == other.average_grade()


class Reviewer(Mentor):
    """Проверяющий домашние задания."""

    def rate_hw(self, student, course, grade):
        """Выставить студенту оценку за домашнее задание."""
        if (
            not isinstance(student, Student)
            or course not in self.courses_attached
            or course not in student.courses_in_progress
            or type(grade) is not int
            or not 1 <= grade <= 10
        ):
            return 'Ошибка'

        if course not in student.grades:
            student.grades[course] = []
        student.grades[course].append(grade)
        return None

    def __str__(self):
        """Вернуть имя и фамилию проверяющего."""
        return super().__str__()


def average_homework_grade(students, course):
    """Посчитать среднюю оценку студентов по курсу."""
    total = 0
    count = 0
    for student in students:
        course_grades = student.grades.get(course, [])
        total += sum(course_grades)
        count += len(course_grades)
    if count == 0:
        return 0
    return total / count


def average_lecture_grade(lecturers, course):
    """Посчитать среднюю оценку лекторов по курсу."""
    total = 0
    count = 0
    for lecturer in lecturers:
        course_grades = lecturer.grades.get(course, [])
        total += sum(course_grades)
        count += len(course_grades)
    if count == 0:
        return 0
    return total / count

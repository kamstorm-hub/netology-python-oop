"""Describe students, mentors, lecturers, and homework reviewers."""


class Student:
    """Store a student's courses and homework grades."""

    def __init__(self, name, surname, gender):
        """Create a student with separate course lists and grades."""
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        """Rate a lecturer on a shared course or return an error."""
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
        """Return the mean of all homework grades, or zero if empty."""
        total = 0
        count = 0
        for course_grades in self.grades.values():
            total += sum(course_grades)
            count += len(course_grades)
        if count == 0:
            return 0
        return total / count

    def __str__(self):
        """Return the student's name, grades, and course lists."""
        return (
            f'Имя: {self.name}\n'
            f'Фамилия: {self.surname}\n'
            f'Средняя оценка за домашние задания: {self.average_grade()}\n'
            f'Курсы в процессе изучения: '
            f'{", ".join(self.courses_in_progress)}\n'
            f'Завершенные курсы: {", ".join(self.finished_courses)}'
        )

    def __lt__(self, other):
        """Compare homework means for two students."""
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __gt__(self, other):
        """Compare homework means for two students."""
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() > other.average_grade()

    def __eq__(self, other):
        """Check whether two students have equal homework means."""
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() == other.average_grade()


class Mentor:
    """Store common mentor details and attached courses."""

    def __init__(self, name, surname):
        """Create a mentor with an empty list of attached courses."""
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        """Return the mentor's name and surname."""
        return f'Имя: {self.name}\nФамилия: {self.surname}'


class Lecturer(Mentor):
    """Receive lecture grades from students."""

    def __init__(self, name, surname):
        """Create a lecturer with a separate grade dictionary."""
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        """Return the mean of all lecture grades, or zero if empty."""
        total = 0
        count = 0
        for course_grades in self.grades.values():
            total += sum(course_grades)
            count += len(course_grades)
        if count == 0:
            return 0
        return total / count

    def __str__(self):
        """Return the lecturer's name and average lecture grade."""
        return (
            f'{super().__str__()}\n'
            f'Средняя оценка за лекции: {self.average_grade()}'
        )

    def __lt__(self, other):
        """Compare lecture means for two lecturers."""
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __gt__(self, other):
        """Compare lecture means for two lecturers."""
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() > other.average_grade()

    def __eq__(self, other):
        """Check whether two lecturers have equal lecture means."""
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() == other.average_grade()


class Reviewer(Mentor):
    """Give homework grades to students on shared courses."""

    def rate_hw(self, student, course, grade):
        """Rate a student's homework or return an error."""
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
        """Return the reviewer's name and surname."""
        return super().__str__()


def average_homework_grade(students, course):
    """Return the mean of all student grades for a course, or zero."""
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
    """Return the mean of all lecturer grades for a course, or zero."""
    total = 0
    count = 0
    for lecturer in lecturers:
        course_grades = lecturer.grades.get(course, [])
        total += sum(course_grades)
        count += len(course_grades)
    if count == 0:
        return 0
    return total / count

"""Check homework requirements and study group boundary cases."""

import unittest

from models import (
    Lecturer,
    Mentor,
    Reviewer,
    Student,
    average_homework_grade,
    average_lecture_grade,
)


class StudyGroupTests(unittest.TestCase):
    """Check inherited data, grading permissions, output, and means."""

    def setUp(self):
        """Create participants who share the Python course."""
        self.student = Student('Ольга', 'Алёхина', 'Ж')
        self.lecturer = Lecturer('Иван', 'Иванов')
        self.reviewer = Reviewer('Пётр', 'Петров')
        self.student.courses_in_progress.append('Python')
        self.lecturer.courses_attached.append('Python')
        self.reviewer.courses_attached.append('Python')

    def test_inheritance_and_separate_attributes(self):
        """Keep courses and grades separate for different objects."""
        lecturer = Lecturer('Анна', 'Орлова')
        reviewer = Reviewer('Игорь', 'Волков')
        student = Student('Алексей', 'Морозов', 'М')
        self.assertIsInstance(lecturer, Mentor)
        self.assertIsInstance(reviewer, Mentor)
        self.assertEqual(lecturer.courses_attached, [])
        self.assertEqual(reviewer.courses_attached, [])
        self.assertEqual(student.courses_in_progress, [])
        self.student.grades['Python'] = [10]
        self.lecturer.grades['Python'] = [9]
        self.assertEqual(student.grades, {})
        self.assertEqual(lecturer.grades, {})

    def test_homework_grading_permissions(self):
        """Allow homework grading only through a reviewer."""
        self.assertFalse(hasattr(Mentor('Имя', 'Фамилия'), 'rate_hw'))
        self.assertFalse(hasattr(self.lecturer, 'rate_hw'))
        self.assertIsNone(self.reviewer.rate_hw(self.student, 'Python', 1))
        self.assertIsNone(self.reviewer.rate_hw(self.student, 'Python', 10))
        self.assertEqual(self.student.grades, {'Python': [1, 10]})
        self.assertEqual(
            self.reviewer.rate_hw(self.lecturer, 'Python', 8), 'Ошибка'
        )

    def test_lecture_example(self):
        """Reproduce valid and rejected calls from the assignment."""
        self.student.courses_in_progress.append('Java')
        self.lecturer.courses_attached.append('C++')
        self.assertIsNone(
            self.student.rate_lecture(self.lecturer, 'Python', 7)
        )
        for target, course in [
            (self.lecturer, 'Java'),
            (self.lecturer, 'C++'),
            (self.reviewer, 'Python'),
            (None, 'Python'),
        ]:
            with self.subTest(target=target, course=course):
                self.assertEqual(
                    self.student.rate_lecture(target, course, 8), 'Ошибка'
                )
        self.assertEqual(self.lecturer.grades, {'Python': [7]})

    def test_both_grading_methods_reject_invalid_grades(self):
        """Reject invalid grades without changing either dictionary."""
        for grade in [0, -1, 11, 5.5, '8', True, False, None]:
            with self.subTest(grade=grade):
                self.assertEqual(
                    self.student.rate_lecture(
                        self.lecturer, 'Python', grade
                    ),
                    'Ошибка',
                )
                self.assertEqual(
                    self.reviewer.rate_hw(self.student, 'Python', grade),
                    'Ошибка',
                )
        self.assertEqual(self.student.grades, {})
        self.assertEqual(self.lecturer.grades, {})

    def test_course_permissions_in_both_directions(self):
        """Reject courses missing from either participant's list."""
        self.student.finished_courses.append('Git')
        self.reviewer.courses_attached.append('Git')
        self.lecturer.courses_attached.append('Git')
        for course in ['Git', 'Java']:
            with self.subTest(course=course):
                self.assertEqual(
                    self.reviewer.rate_hw(self.student, course, 8), 'Ошибка'
                )
                self.assertEqual(
                    self.student.rate_lecture(self.lecturer, course, 8),
                    'Ошибка',
                )
        self.student.courses_in_progress.append('Java')
        self.assertEqual(
            self.reviewer.rate_hw(self.student, 'Java', 8), 'Ошибка'
        )
        self.assertEqual(
            self.student.rate_lecture(self.lecturer, 'Java', 8), 'Ошибка'
        )

    def test_string_formats(self):
        """Match the required fields and course list formatting."""
        self.student.grades = {'Python': [9, 10]}
        self.student.courses_in_progress.append('Git')
        self.student.finished_courses.append('Введение в программирование')
        self.lecturer.grades = {'Python': [9, 10]}
        self.assertEqual(str(self.reviewer), 'Имя: Пётр\nФамилия: Петров')
        self.assertEqual(
            str(Mentor('Андрей', 'Иванов')),
            'Имя: Андрей\nФамилия: Иванов',
        )
        self.assertEqual(
            str(self.lecturer),
            'Имя: Иван\nФамилия: Иванов\nСредняя оценка за лекции: 9.5',
        )
        self.assertEqual(
            str(self.student),
            'Имя: Ольга\nФамилия: Алёхина\n'
            'Средняя оценка за домашние задания: 9.5\n'
            'Курсы в процессе изучения: Python, Git\n'
            'Завершенные курсы: Введение в программирование',
        )

    def test_average_counts_all_grades(self):
        """Weight every grade equally, even with uneven course sizes."""
        for person in [self.student, self.lecturer]:
            with self.subTest(person=person):
                self.assertEqual(person.average_grade(), 0)
                person.grades = {'Python': [10], 'Git': [2, 4]}
                self.assertAlmostEqual(person.average_grade(), 16 / 3)

    def test_comparisons(self):
        """Compare averages for each supported type, including ties."""
        pairs = [
            (self.student, Student('Анна', 'Орлова', 'Ж')),
            (self.lecturer, Lecturer('Пётр', 'Петров')),
        ]
        for first, second in pairs:
            with self.subTest(first=first):
                self.assertEqual(first, second)
                first.grades = {'Python': [10, 8]}
                second.grades = {'Python': [9]}
                self.assertEqual(first, second)
                second.grades = {'Python': [8]}
                self.assertGreater(first, second)
                self.assertLess(second, first)
                self.assertNotEqual(first, second)

    def test_comparisons_reject_other_types(self):
        """Return NotImplemented when a comparison has another type."""
        for person, other in [
            (self.student, self.lecturer),
            (self.lecturer, self.student),
            (self.student, 10),
            (self.lecturer, None),
        ]:
            with self.subTest(person=person, other=other):
                self.assertIs(person.__lt__(other), NotImplemented)
                self.assertIs(person.__gt__(other), NotImplemented)
                self.assertIs(person.__eq__(other), NotImplemented)
                self.assertFalse(person == other)
                with self.assertRaises(TypeError):
                    person < other
                with self.assertRaises(TypeError):
                    person > other

    def test_group_averages(self):
        """Include every course grade and handle absent course data."""
        second_student = Student('Анна', 'Орлова', 'Ж')
        second_lecturer = Lecturer('Пётр', 'Петров')
        for first, second, function in [
            (self.student, second_student, average_homework_grade),
            (self.lecturer, second_lecturer, average_lecture_grade),
        ]:
            with self.subTest(function=function.__name__):
                self.assertEqual(function([], 'Python'), 0)
                self.assertEqual(function([first, second], 'Python'), 0)
                first.grades = {'Python': [10], 'Git': [1]}
                second.grades = {'Python': [2, 4]}
                self.assertAlmostEqual(
                    function([first, second], 'Python'), 16 / 3
                )
                self.assertEqual(function([first, second], 'Git'), 1)
                self.assertEqual(function([first, second], 'Java'), 0)


if __name__ == '__main__':
    unittest.main()

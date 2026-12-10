"""Проверки оценок и сравнения участников."""

import unittest

from models import (
    Lecturer,
    Mentor,
    Reviewer,
    Student,
    average_homework_grade,
    average_lecture_grade,
)


class GroupTests(unittest.TestCase):
    """Проверки работы учебной группы."""

    def setUp(self):
        """Создать участников курса Python."""
        self.student = Student('Ольга', 'Алёхина', 'Ж')
        self.lecturer = Lecturer('Иван', 'Иванов')
        self.reviewer = Reviewer('Пётр', 'Петров')
        self.student.courses_in_progress.append('Python')
        self.lecturer.courses_attached.append('Python')
        self.reviewer.courses_attached.append('Python')

    def test_inheritance(self):
        """Проверить наследование и отдельные списки курсов."""
        self.assertIsInstance(self.lecturer, Mentor)
        self.assertIsInstance(self.reviewer, Mentor)
        other = Lecturer('Анна', 'Орлова')
        self.assertEqual(other.courses_attached, [])
        self.assertFalse(hasattr(self.lecturer, 'rate_hw'))

    def test_grades(self):
        """Проверить выставление оценок студенту и лектору."""
        self.reviewer.rate_hw(self.student, 'Python', 10)
        self.student.rate_lecture(self.lecturer, 'Python', 8)
        self.assertEqual(self.student.grades, {'Python': [10]})
        self.assertEqual(self.lecturer.grades, {'Python': [8]})

    def test_errors(self):
        """Проверить неверный курс, получателя и оценку."""
        self.assertEqual(
            self.student.rate_lecture(self.reviewer, 'Python', 8), 'Ошибка'
        )
        self.assertEqual(
            self.student.rate_lecture(self.lecturer, 'Java', 8), 'Ошибка'
        )
        self.assertEqual(
            self.reviewer.rate_hw(self.student, 'Python', 11), 'Ошибка'
        )
        self.assertEqual(self.student.grades, {})
        self.assertEqual(self.lecturer.grades, {})

    def test_averages(self):
        """Проверить средние с разным количеством оценок."""
        other = Student('Алексей', 'Морозов', 'М')
        self.student.grades = {'Python': [10], 'Git': [2, 4]}
        other.grades = {'Python': [2, 4]}
        self.assertAlmostEqual(self.student.average_grade(), 16 / 3)
        self.assertAlmostEqual(
            average_homework_grade([self.student, other], 'Python'), 16 / 3
        )
        self.lecturer.grades = {'Python': [8, 10]}
        self.assertEqual(average_lecture_grade([self.lecturer], 'Python'), 9)
        self.assertEqual(average_homework_grade([], 'Python'), 0)

    def test_comparison(self):
        """Проверить сравнение студентов и лекторов."""
        for first, second in [
            (self.student, Student('Анна', 'Орлова', 'Ж')),
            (self.lecturer, Lecturer('Пётр', 'Петров')),
        ]:
            self.assertEqual(first.average_grade(), 0)
            self.assertEqual(first, second)
            first.grades = {'Python': [10, 8]}
            second.grades = {'Python': [7]}
            self.assertGreater(first, second)
            self.assertLess(second, first)
            self.assertNotEqual(first, second)

    def test_string(self):
        """Проверить вывод имени и средней оценки."""
        self.assertEqual(str(self.reviewer), 'Имя: Пётр\nФамилия: Петров')
        self.lecturer.grades = {'Python': [9, 10]}
        self.assertEqual(
            str(self.lecturer),
            'Имя: Иван\nФамилия: Иванов\nСредняя оценка за лекции: 9.5',
        )


if __name__ == '__main__':
    unittest.main()

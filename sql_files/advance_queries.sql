-- FILTER
SELECT * FROM students_student
WHERE status='Active';

-- GROUP BY
SELECT department_id, COUNT(*)
FROM students_student
GROUP BY department_id;

-- JOIN
SELECT s.name, a.title, a.status
FROM students_student s
JOIN students_achievement a
ON s.id = a.student_id;

-- AGGREGATE
SELECT COUNT(*) FROM students_achievement;
SELECT MAX(created_at) FROM students_student;

-- VIEW
CREATE VIEW active_students AS
SELECT name, register_number
FROM students_student
WHERE status='Active';

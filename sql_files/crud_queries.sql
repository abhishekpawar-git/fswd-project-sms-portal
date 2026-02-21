-- INSERT
INSERT INTO students_student
(name,email,register_number,course,batch,status,created_at,department_id)
VALUES ('Test User','test@mail.com','REG900','BSc','2024','Active',NOW(),1);

-- READ
SELECT * FROM students_student;

-- UPDATE
UPDATE students_student
SET course='BSc Data Science'
WHERE register_number='REG900';

-- DELETE
DELETE FROM students_student
WHERE register_number='REG900';

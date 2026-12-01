
-- Day 5: SQL Aggregate Functions

-- 1. Count total students
SELECT COUNT(*)
FROM student;

-- 2. Calculate average marks
SELECT AVG(Marks)
FROM student;

-- 3. Find maximum and minimum marks
SELECT MAX(Marks), MIN(Marks)
FROM student;

-- 4. Calculate total marks department-wise
SELECT Department, SUM(Marks)
FROM student
GROUP BY Department;

-- 5. Display departments with average marks below 75
SELECT Department, AVG(Marks)
FROM student
GROUP BY Department
HAVING AVG(Marks) < 75;

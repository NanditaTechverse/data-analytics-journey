# Day 6 – SQL JOIN Practice with Answers

## Topic: INNER JOIN and LEFT JOIN

### Sample Tables

Use the following tables for all practice questions.

**Table 1: student**

| student_id | name | department |
|---|---|---|
| 1 | Asha | CSE |
| 2 | Riya | ECE |
| 3 | Neha | CSE |
| 4 | Priya | IT |

**Table 2: marks**

| student_id | marks |
|---|---|
| 1 | 85 |
| 2 | 92 |
| 3 | 78 |
| 5 | 88 |

---

## Practice Questions

### Q1. Display the names of students along with their marks using INNER JOIN.

**Answer:**

```sql
SELECT student.name, marks.marks
FROM student
INNER JOIN marks
ON student.student_id = marks.student_id;
```

**Output:**

| name | marks |
|---|---|
| Asha | 85 |
| Riya | 92 |
| Neha | 78 |

---

### Q2. Display all students and their marks using LEFT JOIN.

**Answer:**

```sql
SELECT student.name, marks.marks
FROM student
LEFT JOIN marks
ON student.student_id = marks.student_id;
```

**Output:**

| name | marks |
|---|---|
| Asha | 85 |
| Riya | 92 |
| Neha | 78 |
| Priya | NULL |

---

### Q3. Find the names of students who do not have marks recorded.

**Answer:**

```sql
SELECT student.name
FROM student
LEFT JOIN marks
ON student.student_id = marks.student_id
WHERE marks.student_id IS NULL;
```

**Output:**

| name |
|---|
| Priya |

---

### Q4. Display the names of students who scored more than 80 marks.

**Answer:**

```sql
SELECT student.name, marks.marks
FROM student
INNER JOIN marks
ON student.student_id = marks.student_id
WHERE marks.marks > 80;
```

**Output:**

| name | marks |
|---|---|
| Asha | 85 |
| Riya | 92 |

---

### Q5. Display the names of students belonging to the CSE department along with their marks.

**Answer:**

```sql
SELECT student.name, marks.marks
FROM student
INNER JOIN marks
ON student.student_id = marks.student_id
WHERE student.department = 'CSE';
```

**Output:**

| name | marks |
|---|---|
| Asha | 85 |
| Neha | 78 |

---

### Q6. Display all student names in alphabetical order along with their marks.

**Answer:**

```sql
SELECT student.name, marks.marks
FROM student
LEFT JOIN marks
ON student.student_id = marks.student_id
ORDER BY student.name ASC;
```

**Output:**

| name | marks |
|---|---|
| Asha | 85 |
| Neha | 78 |
| Priya | NULL |
| Riya | 92 |

---

### Q7. Find the total marks of students who have matching records in both tables.

**Answer:**

```sql
SELECT SUM(marks.marks) AS total_marks
FROM student
INNER JOIN marks
ON student.student_id = marks.student_id;
```

**Output:**

| total_marks |
|---:|
| 255 |

---

### Q8. Find the average marks of students who have matching records in both tables.

**Answer:**

```sql
SELECT AVG(marks.marks) AS average_marks
FROM student
INNER JOIN marks
ON student.student_id = marks.student_id;
```

**Output:**

| average_marks |
|---:|
| 85 |

---

## Day 6 SQL Concepts Recap

| Command | Purpose |
|---|---|
| `INNER JOIN` | Returns matching records from both tables |
| `LEFT JOIN` | Returns all records from the left table and matching records from the right |
| `ON` | Specifies the matching condition |
| `WHERE` | Filters records |
| `IS NULL` | Checks for NULL values |
| `ORDER BY` | Sorts the result |
| `SUM()` | Calculates the total |
| `AVG()` | Calculates the average |

**Day 6 SQL Practice Completed:** 8 questions on JOINs, filtering, sorting and aggregate functions.

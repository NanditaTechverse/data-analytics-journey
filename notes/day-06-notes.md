# Day 6 – Python Loops and SQL JOINs

## Part 1: Python

### 1. for loop

A `for` loop is used to iterate over a sequence or execute a block of code a specific number of times.

**Syntax:**

```python
for variable in sequence:
    statements
```

**Example:**

```python
for i in range(1, 6):
    print(i)
```

**Output:**

```text
1
2
3
4
5
```

### 2. while loop

A `while` loop executes a block of code repeatedly as long as the given condition is true.

**Syntax:**

```python
while condition:
    statements
```

**Example:**

```python
i = 1

while i <= 5:
    print(i)
    i += 1
```

**Output:**

```text
1
2
3
4
5
```

Note: Always update the loop variable when necessary to avoid an infinite loop.

### 3. break statement

The `break` statement is used to terminate a loop immediately.

**Example:**

```python
for i in range(1, 6):
    if i == 4:
        break
    print(i)
```

**Output:**

```text
1
2
3
```

### 4. continue statement

The `continue` statement skips the current iteration and moves to the next iteration of the loop.

**Example:**

```python
for i in range(1, 6):
    if i == 3:
        continue
    print(i)
```

**Output:**

```text
1
2
4
5
```

### Difference between break and continue

| break | continue |
|---|---|
| Terminates the loop | Skips the current iteration |
| Control moves outside the loop | Control moves to the next iteration |

### Python practice completed

1. Multiplication table using a `for` loop.
2. Sum of numbers from 1 to 100 using a `while` loop.
3. Print numbers from 1 to 20, skipping 10 using `continue`.

---

## Part 2: SQL

### 1. Introduction to JOIN

A JOIN is used to combine rows from two or more tables based on a related column.

For example, a student table may contain student details, while a marks table contains their marks.

### Sample tables

**student**

| student_id | name | department |
|---|---|---|
| 1 | Asha | CSE |
| 2 | Riya | ECE |
| 3 | Neha | CSE |
| 4 | Priya | IT |

**marks**

| student_id | marks |
|---|---|
| 1 | 85 |
| 2 | 92 |
| 3 | 78 |
| 5 | 88 |

The common column is `student_id`.

### 2. INNER JOIN

INNER JOIN returns only the rows that have matching values in both tables.

**Syntax:**

```sql
SELECT columns
FROM table1
INNER JOIN table2
ON table1.common_column = table2.common_column;
```

**Example:**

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

Student 4 and student 5 are excluded because they do not have matching records in both tables.

### 3. LEFT JOIN

LEFT JOIN returns all rows from the left table and matching rows from the right table.

If no matching record exists, the columns from the right table contain `NULL`.

**Syntax:**

```sql
SELECT columns
FROM table1
LEFT JOIN table2
ON table1.common_column = table2.common_column;
```

**Example:**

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

Priya appears because all records from the left table (`student`) are included.

### 4. Finding records without matching data

LEFT JOIN can be used to find records that do not have a match in another table.

**Example: Find students without marks**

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

Important: Use `IS NULL` to check for NULL values, not `= NULL`.

### 5. Filtering JOIN results

JOINs can be combined with the WHERE clause to filter records.

**Example: Find students scoring more than 80 marks**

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

## Day 6 Learning Summary

### Python
- Learned `for` loop.
- Learned `while` loop.
- Learned `break` and `continue`.
- Completed 3 Python practice programs.

### SQL
- Learned the concept of JOINs.
- Practiced `INNER JOIN`.
- Practiced `LEFT JOIN`.
- Learned to find missing records using `IS NULL`.
- Completed 4 SQL practice queries.

### Key Takeaway

Python loops help automate repetitive tasks, while SQL JOINs help combine related data from multiple tables. Both are important foundations for data analysis.

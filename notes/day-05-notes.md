# Day 5 — Python + SQL Notes
## Data Analytics Learning Journey

---

# Part 1: Python — match-case Statement

## 1. Introduction

The `match-case` statement was introduced in Python 3.10.

It is used for pattern matching and can be an alternative to multiple `if-elif-else` statements when checking a value against different patterns.

### Syntax

```python
match expression:
    case pattern1:
        # code
    case pattern2:
        # code
    case _:
        # default code
```

- `match` checks the given expression.
- `case` compares the expression with a pattern.
- `_` is a wildcard pattern that matches anything and acts as the default case.

## 2. Simple Example

```python
day = 3

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case _:
        print("Invalid day")
```

Output:

```text
Wednesday
```

## 3. Using match-case with User Input

```python
choice = int(input("Enter a number between 1 and 3: "))

match choice:
    case 1:
        print("Start")
    case 2:
        print("Settings")
    case 3:
        print("Exit")
    case _:
        print("Invalid choice")
```

Example output:

```text
Enter a number between 1 and 3: 2
Settings
```

## 4. Multiple Values in One Case

The `|` operator can match more than one value in a single case.

```python
day = 6

match day:
    case 1 | 2 | 3 | 4 | 5:
        print("Weekday")
    case 6 | 7:
        print("Weekend")
    case _:
        print("Invalid day")
```

Output:

```text
Weekend
```

## 5. Using a Guard Condition

A guard is an additional condition written using `if` after a case pattern.

```python
marks = 85

match marks:
    case m if m >= 90:
        print("Grade A")
    case m if m >= 75:
        print("Grade B")
    case m if m >= 40:
        print("Grade C")
    case _:
        print("Fail")
```

Output:

```text
Grade B
```

## 6. Important Points

- `match-case` requires Python 3.10 or later.
- Only the first matching case is executed.
- Python does not automatically fall through to the next case.
- `case _` is used as a default or catch-all case.
- `match-case` is useful for menus, command selection and matching structured data.

## 7. Practice Program

Write a program that accepts a number from 1 to 4 and displays the corresponding season.

Example:

```python
season = int(input("Enter a number (1-4): "))

match season:
    case 1:
        print("Spring")
    case 2:
        print("Summer")
    case 3:
        print("Autumn")
    case 4:
        print("Winter")
    case _:
        print("Invalid choice")
```

---

# Part 2: SQL — Aggregate Functions, GROUP BY and HAVING

## 1. Aggregate Functions

Aggregate functions perform calculations on multiple rows and return a single result.

| Function | Description |
|---|---|
| COUNT() | Counts rows or values |
| SUM() | Calculates the sum |
| AVG() | Calculates the average |
| MAX() | Finds the maximum value |
| MIN() | Finds the minimum value |

## 2. COUNT()

Counts the total number of students.

```sql
SELECT COUNT(*)
FROM student;
```

`COUNT(*)` counts all rows in the table.

## 3. SUM()

Calculates the total marks of all students.

```sql
SELECT SUM(Marks)
FROM student;
```

## 4. AVG()

Calculates the average marks.

```sql
SELECT AVG(Marks)
FROM student;
```

## 5. MAX() and MIN()

Finds the highest and lowest marks.

```sql
SELECT MAX(Marks), MIN(Marks)
FROM student;
```

## 6. GROUP BY

The `GROUP BY` clause groups rows having the same value in a specified column.

It is commonly used with aggregate functions to perform category-wise analysis.

### Example: Average marks department-wise

```sql
SELECT Department, AVG(Marks)
FROM student
GROUP BY Department;
```

### Example: Total marks department-wise

```sql
SELECT Department, SUM(Marks)
FROM student
GROUP BY Department;
```

## 7. HAVING

The `HAVING` clause filters groups created using `GROUP BY`.

### Example: Departments with average marks below 75

```sql
SELECT Department, AVG(Marks)
FROM student
GROUP BY Department
HAVING AVG(Marks) < 75;
```

This displays only those departments whose average marks are below 75.

## 8. Difference Between WHERE and HAVING

| WHERE | HAVING |
|---|---|
| Filters individual rows | Filters groups |
| Applied before grouping | Applied after grouping |
| Cannot directly use aggregate functions in the usual row-filter condition | Commonly used with aggregate functions |

## 9. Important SQL Points

- `COUNT(*)` counts all rows.
- Aggregate functions generally ignore NULL values, except `COUNT(*)`.
- `GROUP BY` creates groups based on column values.
- `HAVING` filters grouped results.
- `WHERE` filters rows before grouping.

## Day 5 Learning Outcome

### Python
- Learned the `match-case` statement.
- Used cases to match different values.
- Practiced multiple patterns using `|`.
- Learned wildcard case `_` and guard conditions.

### SQL
- Practiced `COUNT()`, `SUM()`, `AVG()`, `MAX()` and `MIN()`.
- Used `GROUP BY` for department-wise analysis.
- Used `HAVING` to filter grouped results.

Day 5 focused on Python pattern matching and SQL data summarization.

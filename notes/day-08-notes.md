# Day 08 – Python Functions & SQL Aggregate Functions

## 1. Python – Functions

### 1.1 What is a Function?

A function is a reusable block of code designed to perform a specific task. It helps reduce code repetition, improves readability, and makes programs easier to maintain.

### 1.2 Advantages of Functions
- Code reusability
- Reduces code duplication
- Improves readability
- Makes debugging easier
- Divides complex programs into smaller tasks

### 1.3 Defining a Function

Python uses the `def` keyword to define a function.

**Syntax:**
```python
def function_name():
    # statements
```

**Example:**
```python
def greet():
    print("Hello, Welcome!")

greet()
```

**Output:**
```text
Hello, Welcome!
```

### 1.4 Function with Parameters

Parameters are variables passed inside the function definition to receive values.

```python
def greet(name):
    print("Hello", name)

greet("Nandita")
```

**Output:**
```text
Hello Nandita
```

### 1.5 Function with Return Statement

The `return` statement sends a result back to the function caller.

```python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
```

**Output:**
```text
30
```

### 1.6 Types of Function Arguments

**1. Positional Arguments**

Values are passed according to their position.

```python
def student(name, age):
    print(name, age)

student("Nandita", 19)
```

**2. Keyword Arguments**

Values are passed using parameter names.

```python
def student(name, age):
    print(name, age)

student(age=19, name="Nandita")
```

**3. Default Arguments**

A default value is assigned to a parameter.

```python
def greet(name="Student"):
    print("Hello", name)

greet()
greet("Nandita")
```

**4. Variable-Length Arguments**

`*args` allows a function to accept multiple positional arguments.

```python
def add(*numbers):
    print(sum(numbers))

add(10, 20, 30, 40)
```

**Output:**
```text
100
```

### 1.7 Difference Between print() and return

| print() | return |
|---|---|
| Displays output on the screen | Sends a value back |
| Does not directly provide a reusable result | Result can be stored in a variable |
| Used for displaying information | Used for returning results |

### 1.8 Local and Global Variables

**Local Variable:** A variable declared inside a function. It is accessible within that function.

**Global Variable:** A variable declared outside a function. It can be accessed throughout the program.

```python
x = 10

def display():
    y = 20
    print(x)
    print(y)

display()
```

**Output:**
```text
10
20
```

---

## 2. SQL – Aggregate Functions

### 2.1 What are Aggregate Functions?

Aggregate functions perform calculations on multiple rows of a table and return a single result.

They are commonly used in data analysis and reporting.

### 2.2 Types of Aggregate Functions

**1. COUNT()**

Counts the number of rows or non-NULL values.

```sql
SELECT COUNT(*) FROM student;
```

Counts all rows.

```sql
SELECT COUNT(Marks) FROM student;
```

Counts non-NULL Marks values.

**2. SUM()**

Calculates the total of a numeric column.

```sql
SELECT SUM(Marks) FROM student;
```

**3. AVG()**

Calculates the average of a numeric column.

```sql
SELECT AVG(Marks) FROM student;
```

**4. MAX()**

Returns the highest value.

```sql
SELECT MAX(Marks) FROM student;
```

**5. MIN()**

Returns the lowest value.

```sql
SELECT MIN(Marks) FROM student;
```

### 2.3 Using Aggregate Functions with WHERE

The `WHERE` clause filters rows before aggregate calculations are performed.

```sql
SELECT AVG(Marks)
FROM student
WHERE Department = 'CSE';
```

This calculates the average marks of CSE students.

### 2.4 Using GROUP BY

`GROUP BY` groups rows having the same value in a specified column.

It is commonly used with aggregate functions.

```sql
SELECT Department, AVG(Marks)
FROM student
GROUP BY Department;
```

This displays the average marks of each department.

Another example:

```sql
SELECT Department, COUNT(*)
FROM student
GROUP BY Department;
```

This counts the number of students in each department.

### 2.5 Using HAVING

The `HAVING` clause filters groups after the aggregate calculation.

```sql
SELECT Department, AVG(Marks)
FROM student
GROUP BY Department
HAVING AVG(Marks) > 75;
```

This displays only departments having an average score greater than 75.

### 2.6 Difference Between WHERE and HAVING

| WHERE | HAVING |
|---|---|
| Filters individual rows | Filters groups |
| Applied before GROUP BY | Applied after GROUP BY |
| Generally used without aggregate conditions | Commonly used with aggregate functions |

### 2.7 Aggregate Functions with ORDER BY

```sql
SELECT Department, MAX(Marks)
FROM student
GROUP BY Department
ORDER BY MAX(Marks) DESC;
```

Displays departments ordered by their highest marks in descending order.

### 2.8 Important Points
- Aggregate functions generally ignore NULL values, except `COUNT(*)`, which counts rows.
- `COUNT(*)` counts all rows.
- `SUM()` and `AVG()` work with numeric values.
- `MAX()` and `MIN()` can also work with text or date values.
- `GROUP BY` is used to calculate department-wise or category-wise results.
- `HAVING` is used to filter aggregated groups.

---

## 3. Important Interview Questions

### Python

**Q1. What is a function in Python?**

A function is a reusable block of code that performs a specific task.

**Q2. Which keyword is used to define a function?**

The `def` keyword.

**Q3. What is the difference between a parameter and an argument?**

A parameter is a variable in the function definition, whereas an argument is the actual value passed during the function call.

**Q4. What is the purpose of return?**

It sends a result back to the caller.

**Q5. What is the difference between local and global variables?**

Local variables are declared inside a function, while global variables are declared outside functions.

### SQL

**Q1. What are aggregate functions?**

Functions that perform calculations on multiple rows and return a single result.

**Q2. Name five aggregate functions.**

COUNT(), SUM(), AVG(), MAX(), MIN().

**Q3. What

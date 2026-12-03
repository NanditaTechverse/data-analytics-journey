# Day 7 – Overall Learning Notes

## 1. Python – Functions

### What is a Function?
A function is a reusable block of code that performs a specific task. It helps reduce code repetition and makes programs easier to understand.

### Syntax
```python
def function_name():
    # statements
    pass

function_name()
```

### Types of Functions

1. **Built-in functions:** Already available in Python.
   - `print()`
   - `input()`
   - `len()`
   - `sum()`
   - `max()`
   - `min()`

2. **User-defined functions:** Created by programmers using `def`.

### Example
```python
def greet():
    print("Welcome to Python!")

greet()
```

Output:
```text
Welcome to Python!
```

### Parameters and Arguments

- **Parameter:** Variable specified in the function definition.
- **Argument:** Actual value passed when calling the function.

Example:
```python
def greet(name):
    print("Hello", name)

greet("Nandita")
```

Output:
```text
Hello Nandita
```

### Return Statement

The `return` statement sends a result back from a function.

Example:
```python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
```

Output:
```text
30
```

### Important Difference

| print() | return |
|---|---|
| Displays output | Sends a value back |
| Used for displaying information | Used for further calculations |

### Function with Multiple Parameters
```python
def multiply(a, b):
    return a * b

print(multiply(5, 4))
```

Output:
```text
20
```

### Advantages of Functions

1. Code reusability.
2. Reduces repetition.
3. Improves readability.
4. Makes debugging easier.
5. Divides complex programs into smaller tasks.

---

## 2. SQL – Aggregate Functions

### What are Aggregate Functions?

Aggregate functions perform calculations on multiple rows and return a single result.

### Important Aggregate Functions

| Function | Description |
|---|---|
| COUNT() | Counts records |
| SUM() | Calculates total |
| AVG() | Calculates average |
| MAX() | Finds maximum value |
| MIN() | Finds minimum value |

### 1. COUNT()

Counts the number of records.

```sql
SELECT COUNT(*) FROM student;
```

### 2. SUM()

Calculates the total marks.

```sql
SELECT SUM(Marks) FROM student;
```

### 3. AVG()

Calculates average marks.

```sql
SELECT AVG(Marks) FROM student;
```

### 4. MAX()

Finds the highest marks.

```sql
SELECT MAX(Marks) FROM student;
```

### 5. MIN()

Finds the lowest marks.

```sql
SELECT MIN(Marks) FROM student;
```

---

## 3. GROUP BY Clause

### Definition

The GROUP BY clause groups rows having the same values in specified columns.

It is commonly used with aggregate functions.

### Syntax
```sql
SELECT column_name, AGGREGATE_FUNCTION(column_name)
FROM table_name
GROUP BY column_name;
```

### Example: Department-wise Average Marks

```sql
SELECT Department, AVG(Marks)
FROM student
GROUP BY Department;
```

This displays the average marks of each department.

### Example: Count Students Department-wise

```sql
SELECT Department, COUNT(*)
FROM student
GROUP BY Department

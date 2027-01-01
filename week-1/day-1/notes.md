# Week 1 — Day 1: Python Fundamentals

## Learning objectives

Understand Python files, execution, output, comments, variables, assignment, naming conventions and reassignment.

---

## 1. Python files and execution

A Python file contains instructions written in Python and uses the `.py` extension.

Example:

```python
print("Hello World")
```

Execution flow:

```text
Python source file (.py)
          |
          v
Python Interpreter
          |
          v
Execute instructions
          |
          v
Terminal Output
```

Run a Python file in the terminal:

```bash
python3 filename.py
```

**My practical learning:**
- Created `day1_fundamentals.py`.
- Executed it successfully using Python 3.14.4.
- Initially tried `python`, which wasn't available as a command.
- Used `python3` and subsequently verified execution through the existing virtual environment.

## 2. print() function

`print()` is a built-in Python function used to display information.

Syntax:

```python
print(value)
```

General example:

```python
print("Good Morning")
print("Learning Python")
```

Capital markets example:

```python
print("Exchange: NSE")
print("Symbol: AEROFLEX")
```

**Important:** Text inside quotation marks is displayed as text. A variable name without quotation marks displays the value associated with that variable.

## 3. Comments

Comments explain what the code does. Python ignores comments during execution.

Single-line comment:

```python
# This is a comment
print("Hello")
```

Commented-out instruction:

```python
# print("This will not execute")
```

**Common mistake and correction:**

Incorrect:

```python
This is an illustrative example.
```

Correct:

```python
# This is an illustrative example.
```

**My practical learning:**
- Added company information comments.
- Added exchange information comments.
- Commented out a print instruction.
- Encountered and corrected a SyntaxError caused by missing `#`.

## 4. Variables

A variable is a name that refers to a value.

Example:

```python
company = "Aeroflex Industries Limited"
exchange = "NSE"
symbol = "AEROFLEX"
```

Variable-to-value illustration:

```text
company_name  ---------->  "Aeroflex Industries Limited"

exchange      ---------->  "NSE"

symbol        ---------->  "AEROFLEX"
```

Displaying variables:

```python
print(company)
print(exchange)
print(symbol)
```

**Important distinction:**

```python
symbol = "AEROFLEX"
```

Associates the name `symbol` with the value `"AEROFLEX"`.

```python
print(symbol)
```

Displays the value associated with `symbol`.

## 5. Assignment

Assignment associates a variable name with a value.

Syntax:

```python
variable_name = value
```

Example:

```python
trading_date = "2027-01-01"
closing_price = 185.50
traded_volume = 250000
```

Assignment illustration:

```text
       closing_price
              |
              v
           185.50
```

The `=` symbol is the assignment operator.

My understanding:

The assignment operator assigns or binds a name to a value.

**Important:** `=` is different from `==`, which is used for comparison.

## 6. Naming conventions

Python recommends snake_case for variable names.

Example:

```python
company_name = "Aeroflex Industries Limited"
closing_price = 185.50
traded_volume = 250000
```

Naming rules:

1. Variable names cannot start with numbers.
2. Spaces are not allowed.
3. Hyphens are not allowed.
4. Underscores can separate words.
5. Variable names are case-sensitive.
6. Reserved keywords cannot be used as variable names.


Note: `CompanyName` is a valid Python identifier but does not follow the preferred snake_case convention.

## 7. Reassignment

Reassignment means associating an existing variable name with a new value.

Example:

```python
closing_price = 185.50
print(closing_price)

closing_price = 190.25
print(closing_price)
```

Output:

```text
185.5
190.25
```

Visual illustration:

```text
BEFORE

closing_price ------> 185.50


AFTER REASSIGNMENT

closing_price ------> 190.25
```

The variable name is rebound to the new value.

The original numeric value itself is not modified.

**My practical understanding:**

1. Initial value: 185.50
2. Reassigned value: 190.25
3. The variable now refers to 190.25.

---

## 8. Common mistakes encountered

| Mistake | Correction |
|---|---|
| Running `python` when unavailable | Use `python3` |
| Writing explanatory text without `#` | Add `#` |
| Printing fixed text instead of using a variable | Assign the value first, then print the variable |
| Confusing assignment and display | Understand `=` versus `print()` |

---

## 9. Day 1 practical file

File: `day1_fundamentals.py`

The file contains practical examples of:
- Python execution and print statements.
- Company and exchange information.
- Comments and commented-out instructions.
- Variables for company, exchange and symbol.
- Assignment of trading date, closing price and traded volume.
- Reassignment of closing price.

---

## 10. Day 1 completion checklist

- [x] Python files and execution
- [x] print()
- [x] Comments
- [x] Variables
- [x] Assignment
- [x] Naming conventions
- [x] Reassignment
- [x] Practical exercises
- [x] Code review and corrections

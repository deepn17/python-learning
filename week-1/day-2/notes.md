# Week 1 — Day 2: Python Data Types and Type Conversion

## 1. What is a Data Type?

A data type defines the kind of value a variable stores and determines
what operations Python can perform on that value.

Python has four fundamental data types covered today:

| Data Type | Description | Capital Markets Example |
|---|---|---|
| str | Text | "AEROFLEX" |
| int | Whole numbers | 1000 |
| float | Decimal numbers | 245.75 |
| bool | True or False | True |

## 2. Understanding the Four Data Types

### 2.1 String (str)

- Used to store text.
- Enclosed in single or double quotation marks.
- Examples: company name, instrument symbol, exchange and trade side.

```
company = "Aeroflex"
symbol = "AEROFLEX"
exchange = "NSE"
trade_side = "BUY"
```

### 2.2 Integer (int)
- Used to store whole numbers without decimal points.
- Examples: traded quantity, trading volume and number of trades.

```
quantity = 500
trading_volume = 10000
number_of_trades = 250
```

### 2.3 Float (float)
- Used to store numerical values with decimal points.
- Examples: opening price, closing price, highest price and lowest price.

```
opening_price = 245.50
closing_price = 252.75
highest_price = 255.80
lowest_price = 243.25
```

### 2.4 Boolean (bool)
- Used to represent only two values: True or False.
- True and False must start with capital letters.
- Examples: market status, data verification and trade settlement status.

```
is_market_open = True
is_data_verified = True
is_trade_settled = False
```

## 3. Identifying Data Types Using type()

Python provides the built-in type() function to identify the data type
of a variable or value.

### Syntax

```python
type(variable_name)

Example
company = "Aeroflex"
quantity = 500
opening_price = 245.50
is_verified = True

print(type(company))
print(type(quantity))
print(type(opening_price))
print(type(is_verified))

Expected Output
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

Key Learning
- type() identifies the data type of a variable.
- It helps verify whether a value is stored as text, integer,
  float or Boolean.
- It is useful when inspecting market-data inputs.

## 4. Type Conversion
Type conversion means changing a value from one data type to another.

Python provides built-in functions for explicit type conversion.

### 4.1 String to Integer — int()

Used to convert a numeric string into an integer.

Example:

```python
quantity = "15000"

converted_quantity = int(quantity)

print(converted_quantity)
print(type(converted_quantity))

Output:
15000
<class 'int'>
```

### 4.2 String to Float — float()
Used to convert a numeric string into a decimal number.
```
Example:
market_price = "2485.65"

converted_price = float(market_price)

print(converted_price)
print(type(converted_price))

Output:
2485.65
<class 'float'>
```

### 4.3 Numeric Value to String — str()
Used to convert an integer or float into a string.
```
Example:
closing_price = 1525.75

closing_price_text = str(closing_price)

print(closing_price_text)
print(type(closing_price_text))
Output:
1525.75
<class 'str'>
```

### 4.4 Why Type Conversion Matters in Capital Markets
Market-data values may arrive as strings even when they represent
numerical values.

Before performing calculations, they must be converted into
appropriate numerical types.
```
Example:
quantity = "1200"
opening_price = "1250.75"

converted_quantity = int(quantity)
converted_price = float(opening_price)

total_trade_value = converted_quantity * converted_price

print(total_trade_value)


Output:
1500900.0
```

## 5. Implicit vs Explicit Type Conversion

Type conversion can happen in two ways:

### 5.1 Implicit Type Conversion

Implicit conversion happens when Python automatically converts
one data type into another during an operation.

Example:

```python
quantity = 100
price = 245.50

result = quantity + price

print(result)
print(type(result))


Output:
345.5
<class 'float'>
```

Explanation:
- quantity is an integer.
- price is a float.
- Python automatically promotes the integer to a float.
- The result is a float.

### 5.2 Explicit Type Conversion
Explicit conversion happens when the programmer deliberately
converts a value using functions such as int(), float() or str().
```
Example:
market_price = "1525.75"

converted_price = float(market_price)

print(type(market_price))
print(type(converted_price))


Output:
<class 'str'>
<class 'float'>
```

### 5.3 Important TypeError Example
Python does not automatically convert strings into numbers
```
for numerical calculations.
volume = "15000"
additional_volume = 500

print(volume + additional_volume)


This produces a TypeError.

Correction:
converted_volume = int(volume)

total_volume = converted_volume + additional_volume

print(total_volume)


Output:
15500
```

## ## 6. Common Type Conversion Errors

Python may produce errors when a value cannot be converted
or when incompatible data types are used together.

### 6.1 TypeError

A TypeError occurs when an operation is performed on
incompatible data types.

Example:

```python
market_price = "250.75"
quantity = 100

print(market_price + quantity)


Error:
TypeError


Reason:

Python cannot directly add a string and an integer.

Correction:
converted_price = float(market_price)

result = converted_price + quantity

print(result)
```

### 6.2 ValueError
A ValueError occurs when the data type is acceptable,
but the supplied value cannot be converted.
```
Example 1:
price = "245.75INR"
converted_price = float(price)


Reason:

The string contains alphabetic characters and is not
a valid numeric representation.

Example 2:
volume = "25K"
converted_volume = int(volume)


Reason:

The string contains the character K.

Example 3:
price = "245.75"
converted_price = int(price)


Reason:

int() cannot directly convert a decimal-formatted string.
```

### 6.4 Important Learning
- TypeError: Incompatible types used in an operation.
- ValueError: The supplied value cannot be converted as requested.
- Inspect data types using type().
- Convert numeric strings before performing calculations.
- Use the appropriate conversion function for the intended data type.
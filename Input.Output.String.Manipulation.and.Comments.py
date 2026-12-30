# Python Fundamentals – Input, Output, Strings and Comments

A detailed introduction to essential Python programming concepts, including user input, output functions, type conversion, strings, string operations, string methods, indexing, slicing, comments, and escape sequences.

This guide is designed for beginners who want to build a strong foundation in Python programming with simple explanations, practical examples, and outputs.

## Topics Covered

1. User Input – `input()`
2. Output – `print()`
3. Type Conversion
4. Strings in Python
5. String Concatenation
6. String Repetition
7. String Methods
8. String Indexing
9. String Slicing
10. Comments in Python
11. Escape Sequences
12. Practical Python Program

---

## 1. User Input in Python – `input()`

### Definition

The `input()` function is used to accept data entered by the user through the keyboard. It pauses program execution until the user enters a value and presses Enter.

### Syntax

```python
variable = input("Enter your message: ")
```

### Example 1: String Input

```python
name = input("Enter your name: ")

print("Your name is:", name)
```

**Output:**

```text
Enter your name: Bhagesh
Your name is: Bhagesh
```

### Example 2: Integer Input

The `int()` function converts the input string into an integer.

```python
age = int(input("Enter your age: "))

print("Your age is:", age)
```

**Output:**

```text
Enter your age: 20
Your age is: 20
```

### Example 3: Float Input

The `float()` function converts the input string into a floating-point number.

```python
price = float(input("Enter product price: "))

print("Product price:", price)
```

**Output:**

```text
Enter product price: 99.50
Product price: 99.5
```

### Important Points

- `input()` always returns a string.
- `int()` converts a value into an integer.
- `float()` converts a value into a floating-point number.
- `str()` converts a value into a string.
- `bool()` converts a value into a Boolean based on its truth value.

---

## 2. Output in Python – `print()`

### Definition

The `print()` function is used to display information on the console or output screen. It can display text, variables, numerical values, expressions, and calculated results.

### Syntax

```python
print(value)
```

### Example 1: Displaying Text

```python
print("Hello, World!")
```

**Output:**

```text
Hello, World!
```

### Example 2: Displaying Variables

```python
name = "Bhagesh"
age = 20

print(name)
print(age)
```

**Output:**

```text
Bhagesh
20
```

### Example 3: Using f-Strings

```python
name = "Bhagesh"
age = 20

print(f"Hello, {name}! You are {age} years old.")
```

**Output:**

```text
Hello, Bhagesh! You are 20 years old.
```

### Important Parameters

| Parameter | Description |
|---|---|
| `sep` | Specifies the separator between multiple values. |
| `end` | Specifies what to print at the end. |
| `file` | Specifies the output destination. |
| `flush` | Forces the output stream to be flushed. |

### Example: Using `sep` and `end`

```python
print("Python", "Java", "C", sep=" | ")

print("Hello", end=" ")
print("World")
```

**Output:**

```text
Python | Java | C
Hello World
```

---

## 3. Type Conversion in Python

### Definition

Type conversion is the process of converting a value from one data type into another data type.

Python provides built-in functions to perform type conversion.

### Common Type Conversion Functions

| Function | Description | Example |
|---|---|---|
| `int()` | Converts a compatible value into an integer. | `int("10")` → `10` |
| `float()` | Converts a compatible value into a float. | `float("10.5")` → `10.5` |
| `str()` | Converts a value into a string. | `str(100)` → `"100"` |
| `bool()` | Converts a value into a Boolean. | `bool(1)` → `True` |

### Example 1: Integer Conversion

```python
number = int("100")

print(number)
print(type(number))
```

**Output:**

```text
100
<class 'int'>
```

### Example 2: Float Conversion

```python
price = float("99.50")

print(price)
print(type(price))
```

**Output:**

```text
99.5
<class 'float'>
```

### Example 3: String Conversion

```python
number = 100

result = str(number)

print(result)
print(type(result))
```

**Output:**

```text
100
<class 'str'>
```

### Example 4: Boolean Conversion

```python
print(bool(1))
print(bool(0))
print(bool(""))
print(bool("Python"))
```

**Output:**

```text
True
False
False
True
```

**Important Note:** In Python, empty strings and numeric zero are considered `False`. Non-empty strings and non-zero numbers are considered `True`. Therefore, `bool("False")` returns `True`.

---

## 4. Strings in Python

### Definition

A string is a sequence of characters enclosed within single quotes (`' '`), double quotes (`" "`), or triple quotes (`''' '''` or `""" """`).

Strings are used to store textual information such as names, addresses, messages, and descriptions.

### Creating Strings

```python
name = "Bhagesh"
language = 'Python'
message = """Welcome to Python Programming"""

print(name)
print(language)
print(message)
```

**Output:**

```text
Bhagesh
Python
Welcome to Python Programming
```

### Characteristics of Strings

- Strings contain a sequence of characters.
- Strings support indexing and slicing.
- Strings are immutable.
- Strings can contain letters, numbers, symbols, and spaces.
- Python provides several built-in string methods.
- Strings can be concatenated and repeated using operators.

---

## 5. String Operations

### 5.1 String Concatenation

**Definition:** String concatenation means joining two or more strings using the addition (`+`) operator.

```python
first_name = "John"
last_name = "Doe"

full_name = first_name + " " + last_name

print(full_name)
```

**Output:**

```text
John Doe
```

### 5.2 String Repetition

**Definition:** String repetition means repeating a string multiple times using the multiplication (`*`) operator.

```python
greeting = "Hello! " * 3

print(greeting)
```

**Output:**

```text
Hello! Hello! Hello!
```

---

## 6. String Methods

### Definition

String methods are built-in operations provided by Python to perform different operations on strings, such as changing letter cases, removing spaces, replacing characters, and checking string content.

### Important String Methods

| Method | Description |
|---|---|
| `upper()` | Converts all characters to uppercase. |
| `lower()` | Converts all characters to lowercase. |
| `capitalize()` | Converts the first character to uppercase and the remaining characters to lowercase. |
| `title()` | Converts the first character of each word to uppercase. |
| `strip()` | Removes leading and trailing whitespace. |
| `lstrip()` | Removes leading whitespace. |
| `rstrip()` | Removes trailing whitespace. |
| `replace()` | Replaces a specified substring with another substring. |
| `find()` | Returns the first matching position or `-1` if not found. |
| `count()` | Counts occurrences of a substring. |
| `startswith()` | Checks whether a string starts with specified characters. |
| `endswith()` | Checks whether a string ends with specified characters. |

### Example

```python
message = "  Hello, World!  "

print(message.strip())
print(message.upper())
print(message.lower())
print(message.replace("World", "Python"))
```

**Output:**

```text
Hello, World!
  HELLO, WORLD!
  hello, world!
  Hello, Python!
```

**Important Note:** Strings are immutable in Python. String methods generally return a new string instead of modifying the original string.

---

## 7. String Indexing

### Definition

Indexing is the process of accessing individual characters from a string using their position numbers.

Python uses zero-based indexing, which means the first character starts at index `0`.

### 7.1 Positive Indexing

```python
text = "Python"

print(text[0])
print(text[2])
print(text[5])
```

**Output:**

```text
P
t
n
```

**Index Positions:**

| Character | P | y | t | h | o | n |
|---|---|---|---|---|---|---|
| Index | 0 | 1 | 2 | 3 | 4 | 5 |

### 7.2 Negative Indexing

Negative indexing allows us to access characters starting from the end of a string. The last character has index `-1`.

```python
text = "Python"

print(text[-1])
print(text[-3])
print(text[-6])
```

**Output:**

```text
n
h
P
```

**Index Positions:**

| Character | P | y | t | h | o | n |
|---|---|---|---|---|---|---|
| Index | -6 | -5 | -4 | -3 | -2 | -1 |

### Important Points

- Positive indexing starts from `0`.
- Negative indexing starts from `-1`.
- The last character can be accessed using `-1`.
- Accessing an index outside the string length raises an `IndexError`.

---

## 8. String Slicing

### Definition

String slicing is the process of extracting a portion of a string using a specified range of index positions.

### Syntax

```python
string[start:stop:step]
```

**Parameters:**

- `start`: Starting index (included).
- `stop`: Ending index (excluded).
- `step`: Number of positions to move between characters.

### Example 1: Basic Slicing

```python
text = "Python Programming"

print(text[0:6])
print(text[:6])
print(text[7:])
```

**Output:**

```text
Python
Python
Programming
```

### Example 2: Using Step

```python
text = "Python"

print(text[0:6:2])
print(text[::2])
```

**Output:**

```text
Pto
Pto
```

### Example 3: Negative Slicing

```python
text = "Python"

print(text[-3:])
print(text[:-2])
```

**Output:**

```text
hon
Pyth
```

### Example 4: Reversing a String

```python
text = "Python"

print(text[::-1])
```

**Output:**

```text
nohtyP
```

**Important Note:** The stop index is always excluded from the slicing result. Slicing generally does not raise an `IndexError` when the specified boundaries are outside the string length.

---

## 9. Comments in Python

### Definition

Comments are non-executable explanations written inside a Python program to describe the code, provide information, and make the program easier to understand.

### 9.1 Single-Line Comments

Single-line comments begin with the hash (`#`) symbol.

```python
# This is a single-line comment

print("Hello, World!")
```

**Output:**

```text
Hello, World!
```

### 9.2 Multi-Line Comments

Python does not have a dedicated multi-line comment symbol. Multiple lines can be commented using the `#` symbol on each line.

```python
# This is a multi-line comment.
# It explains the purpose of the program.
# Python ignores these comment lines.

print("Hello, Python!")
```

**Output:**

```text
Hello, Python!
```

### Using Triple Quotes

Triple-quoted strings (`''' '''` or `""" """`) are commonly used for multi-line strings and documentation strings (docstrings).

```python
"""
This program demonstrates
Python programming basics.
"""

print("Welcome to Python")
```

**Output:**

```text
Welcome to Python
```

**Important Note:** Triple quotes create string literals, not actual comments. When placed as the first statement in a module, function, or class, they can serve as documentation strings (docstrings).

---

## 10. Escape Sequences in Python

### Definition

Escape sequences are special character combinations that begin with a backslash (`\`) and are used to represent special characters inside strings.

### Common Escape Sequences

| Escape Sequence | Meaning |
|---|---|
| `\n` | New line |
| `\t` | Horizontal tab |
| `\\` | Backslash |
| `\'` | Single quote |
| `\"` | Double quote |
| `\r` | Carriage return |
| `\b` | Backspace |
| `\f` | Form feed |
| `\v` | Vertical tab |

### Example 1: New Line

```python
print("Hello\nWorld")
```

**Output:**

```text
Hello
World
```

### Example 2: Tab Space

```python
print("Hello\tPython")
```

**Output:**

```text
Hello   Python
```

### Example 3: Backslash

```python
print("C:\\Users\\Bhagesh")
```

**Output:**

```text
C:\Users\Bhagesh
```

### Example 4: Quotes

```python
print("It\'s Python")
print("He said, \"Hello!\"")
```

**Output:**

```text
It's Python
He said, "Hello!"
```

### Example 5: Raw Strings

A raw string uses the `r` or `R` prefix. It prevents most backslash escape sequences from being interpreted.

```python
path = r"C:\Users\Bhagesh\Documents"

print(path)
```

**Output:**

```text
C:\Users\Bhagesh\Documents
```

**Note:** A raw string cannot end with an odd number of backslashes because the final backslash would escape the closing quote.

---

## 11. Complete Practical Python Program

This program combines user input, output, type conversion, strings, string methods, indexing, slicing, and f-strings.

### Program

```python
# Python Fundamentals Practical Program

# Taking input from the user
name = input("Enter your name: ").strip()
age = int(input("Enter your age: "))

# Checking whether the name is empty
if not name:
    print("Please enter a valid name.")

else:
    # Displaying output
    print("\n--- User Information ---")
    print(f"Hello, {name}!")
    print(f"Your age is {age}")

    # String methods
    print("\n--- String Methods ---")
    print("Uppercase:", name.upper())
    print("Lowercase:", name.lower())
    print("Title:", name.title())

    # String indexing
    print("\n--- String Indexing ---")
    print("First character:", name[0])
    print("Last character:", name[-1])

    # String slicing
    print("\n--- String Slicing ---")
    print("First three characters:", name[:3])

    # Final message
    print("\nThank you for learning Python!")
```

### Sample Output

```text
Enter your name: Bhagesh
Enter your age: 20

--- User Information ---
Hello, Bhagesh!
Your age is 20

--- String Methods ---
Uppercase: BHAGESH
Lowercase: bhagesh
Title: Bhagesh

--- String Indexing ---
First character: B
Last character: h

--- String Slicing ---
First three characters: Bha

Thank you for learning Python!
```

**Note:** This program assumes the user enters a valid integer for age. Entering non-numeric input will raise a `ValueError`.

---

## 12. Quick Revision Table

| Concept | Main Purpose |
|---|---|
| `input()` | Accepts user input |
| `print()` | Displays output |
| `int()` | Converts a value into an integer |
| `float()` | Converts a value into a floating-point number |
| `str()` | Converts a value into a string |
| `bool()` | Converts a value into a Boolean |
| `+` | Joins strings |
| `*` | Repeats strings |
| `upper()` | Converts to uppercase |
| `lower()` | Converts to lowercase |
| `strip()` | Removes leading and trailing whitespace |
| Indexing | Accesses individual characters |
| Slicing | Extracts a portion of a string |
| `#` | Creates a single-line comment |
| `\n` | Inserts a new line |
| `\t` | Inserts a horizontal tab |

---

## 13. Conclusion

Python provides simple and powerful built-in functions and operations to handle user input, display output, and manipulate strings.

The `input()` and `print()` functions help users interact with programs. Type conversion allows data to be converted between different types. String operations such as concatenation, repetition, indexing, slicing, and string methods make text processing easier.

Comments improve code readability, while escape sequences help format strings.

These concepts form the foundation for learning advanced Python programming, including operators, conditional statements, loops, functions, and data structures.

---

## Author

**Bhagesh C**

GitHub: [Add your GitHub profile link here](https://github.com/)

**Keep Learning. Keep Building. Keep Coding.** 🚀

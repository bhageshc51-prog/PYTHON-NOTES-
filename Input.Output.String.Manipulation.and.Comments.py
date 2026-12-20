# Python Fundamentals – Input, Output, Strings and Comments

A detailed introduction to essential Python programming concepts, including user input, output functions, type conversion, string operations, string methods, indexing, slicing, comments, and escape sequences.

## 📚 Topics Covered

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

The `int()` function converts user input into an integer.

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

The `float()` function converts user input into a decimal number.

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
- `bool()` converts a value into a Boolean.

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
| `sep` | Specifies the separator between values. |
| `end` | Specifies what to print at the end. |
| `file` | Specifies an output destination. |
| `flush` | Forces output to be flushed. |

Example:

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

## 3. Strings in Python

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

---

## 4. String Operations

### 4.1 String Concatenation

**Definition:** String concatenation means joining two or more strings using the `+` operator.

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

### 4.2 String Repetition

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

## 5. String Methods

### Definition

String methods are built-in functions provided by Python to perform operations on strings, such as changing letter cases, removing spaces, replacing characters, and checking string content.

### Important String Methods

| Method | Description |
|---|---|
| `upper()` | Converts all characters to uppercase. |
| `lower()` | Converts all characters to lowercase. |
| `capitalize()` | Capitalizes the first character. |
| `title()` | Capitalizes the first letter of each word. |
| `strip()` | Removes leading and trailing whitespace. |
| `lstrip()` | Removes leading whitespace. |
| `rstrip()` | Removes trailing whitespace. |
| `replace()` | Replaces a substring with another substring. |
| `find()` | Returns the first matching position. |
| `count()` | Counts occurrences of a substring. |
| `startswith()` | Checks the starting characters. |
| `endswith()` | Checks the ending characters. |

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

**Note:** String methods generally return a new string. They do not modify the original string because strings are immutable.

---

## 6. String Indexing

### Definition

Indexing is the process of accessing individual characters from a string using their position numbers.

Python uses zero-based indexing, which means the first character starts at index `0`.

### 6.1 Positive Indexing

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

Index positions:

| Character | P | y | t | h | o | n |
|---|---|---|---|---|---|---|
| Index | 0 | 1 | 2 | 3 | 4 | 5 |

### 6.2 Negative Indexing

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

Index positions:

| Character | P | y | t | h | o | n |
|---|---|---|---|---|---|---|
| Index | -6 | -5 | -4 | -3 | -2 | -1 |

### Important Points

- Positive indexing starts from `0`.
- Negative indexing starts from `-1`.
- Accessing an index outside the string length raises an `IndexError`.

---

## 7. String Slicing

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

---

## 8. Comments in Python

### Definition

Comments are non-executable statements written inside a Python program to explain the code, provide information, and make the program easier to understand.

### 8.1 Single-Line Comments

Single-line comments begin with the hash (`#`) symbol.

```python
# This is a single-line comment

print("Hello, World!")
```

**Output:**

```text
Hello, World!
```

### 8.2 Multi-Line Comments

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

Triple-quoted strings (`''' '''` or `""" """`) are commonly used for multi-line text and documentation strings (docstrings).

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

**Note:** Triple quotes create string literals, not actual comments. When used as a function, class, or module docstring, they provide documentation.

---

## 9. Escape Sequences in Python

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
Hello    Python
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

---

## 10. Complete Practical Python Program

This program combines user input, output, type conversion, strings, string methods, indexing, slicing, and f-strings.

```python
# Python Fundamentals Practical Program

# Taking input from the user
name = input("Enter your name: ")
age = int(input("Enter your age: "))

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

# Escape sequences
print("\nThank you for learning Python!")
```

**Sample Output:**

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

**Note:** This program assumes the user enters a non-empty name and a valid integer age.

---

## 11. Quick Revision Table

| Concept | Main Purpose |
|---|---|
| `input()` | Accepts user input |
| `print()` | Displays output |
| `int()` | Converts a value into an integer |
| `float()` | Converts a value into a decimal number |
| `str()` | Converts a value into a string |
| `+` | Joins strings |
| `*` | Repeats strings |
| `upper()` | Converts to uppercase |
| `lower()` | Converts to lowercase |
| Indexing | Accesses individual characters |
| Slicing | Extracts a portion of a string |
| `#` | Creates a single-line comment |
| `\n` | Inserts a new line |
| `\t` | Inserts a tab space |

---

## 12. Conclusion

Python provides simple and powerful built-in functions and operations to handle user input, display output, and manipulate strings.

The `input()` and `print()` functions help users interact with programs. String operations such as concatenation, repetition, indexing, slicing, and string methods make text processing easier. Comments improve code readability, while escape sequences help format strings.

These concepts form the foundation for learning advanced Python programming, including operators, conditional statements, loops, functions, and data structures.

---

## Author

**Bhagesh C**

GitHub: [Add your GitHub profile link here]

**Keep Learning. Keep Building. Keep Coding.** 🚀


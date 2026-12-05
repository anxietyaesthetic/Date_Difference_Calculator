# 📅 Date Difference Calculator

A simple graphical Date Difference Calculator developed in **Python** using Tkinter. This application allows users to enter two dates and calculate the exact difference between them in years, months, and days.

The project demonstrates fundamental Python programming concepts, including functions, exception handling, date manipulation, GUI development, and user interaction.

---

## 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Technologies and Libraries](#-technologies-and-libraries)
- [Understanding the Code](#-understanding-the-code)
  - [1. Importing Libraries](#1-importing-libraries)
  - [2. Creating the Calculation Function](#2-creating-the-calculation-function)
  - [3. Reading User Input](#3-reading-user-input)
  - [4. Converting Strings into Dates](#4-converting-strings-into-dates)
  - [5. Calculating the Difference](#5-calculating-the-difference)
  - [6. Displaying the Result](#6-displaying-the-result)
  - [7. Handling Errors](#7-handling-errors)
  - [8. Creating the GUI](#8-creating-the-gui)
  - [9. Running the Application](#9-running-the-application)
- [Program Execution Flow](#-program-execution-flow)
- [GUI Components Explained](#-gui-components-explained)
- [Installation and Execution](#-installation-and-execution)
- [Example](#-example)
- [Python Concepts Learned](#-python-concepts-learned)
- [Possible Improvements](#-possible-improvements)

---

## 🔍 Project Overview

The Date Difference Calculator is a desktop application that calculates the calendar difference between two dates.

Instead of displaying the result as a total number of days, the application separates the difference into three components:

- **Years:** The number of complete calendar years.
- **Months:** The remaining complete calendar months.
- **Days:** The remaining days.

For example, entering January 1, 2020, as the first date and March 15, 2023, as the second date produces:

```text
The difference is: 3 years, 2 months, and 14 days.
```

The application uses a graphical interface, meaning users do not need to interact with the Python console.

---

## 🛠 Technologies and Libraries

The project uses Python and three primary libraries.

| Library | Purpose |
|---|---|
| `tkinter` | Creates the graphical user interface (GUI). |
| `tkinter.ttk` | Provides themed graphical components. |
| `datetime` | Converts and manipulates dates. |
| `dateutil.relativedelta` | Calculates calendar differences in years, months, and days. |

### Understanding the imports

```python
import tkinter as tk
from tkinter import ttk
import datetime
from dateutil.relativedelta import relativedelta
```

**1. Tkinter**

Tkinter is Python's standard GUI library. It allows developers to create desktop applications containing windows, buttons, labels, and input fields.

**2. ttk**

The `ttk` module provides themed widgets, giving the application a more polished appearance.

**3. datetime**

The `datetime` module handles date and time operations. In this project, it converts text entered by the user into Python date objects.

**4. relativedelta**

The `relativedelta` function comes from the external `python-dateutil` package.

Unlike a basic subtraction of dates, it can express a difference in calendar years, months, and days.

---

## 🧠 Understanding the Code

### 1. Importing Libraries

The program begins by importing the necessary libraries.

```python
import tkinter as tk
from tkinter import ttk
import datetime
from dateutil.relativedelta import relativedelta
```

**What happens here?**

Python loads the modules needed to execute the application.

Think of imports as tools in a toolbox:

- Tkinter provides the tools to build the interface.
- Datetime provides the tools to work with dates.
- Relativedelta provides the tools to calculate calendar differences.

### 2. Creating the Calculation Function

```python
def calculate_date_difference():
    """Calculates and displays the date difference."""
```

The `def` keyword defines a function.

In this case, the function is named `calculate_date_difference()`.

Its responsibility is to:

1. Retrieve the dates entered by the user.
2. Convert the dates into recognizable Python date objects.
3. Calculate the difference.
4. Display the result.

The function does not execute automatically when Python encounters its definition. It executes when the user clicks the Calculate button.

### 3. Reading User Input

```python
date1_str = date1_entry.get()
date2_str = date2_entry.get()
```

The `.get()` method retrieves the text entered into each input field.

- `date1_entry.get()` retrieves the first date.
- `date2_entry.get()` retrieves the second date.

The values are initially stored as strings.

For example:

```python
date1_str = "2020-01-01"
date2_str = "2023-03-15"
```

**Important:** Python cannot directly perform calendar calculations using ordinary text strings. The strings must first be converted into date objects.

### 4. Converting Strings into Dates

```python
date1 = datetime.datetime.strptime(date1_str, "%Y-%m-%d")
date2 = datetime.datetime.strptime(date2_str, "%Y-%m-%d")
```

The `strptime()` method converts a string into a Python datetime object.

The format `"%Y-%m-%d"` tells Python how to interpret the input.

| Format | Meaning | Example |
|---|---|---|
| `%Y` | Four-digit year | 2026 |
| `%m` | Two-digit month | 12 |
| `%d` | Two-digit day | 05 |

Therefore:

```text
2026-12-05
```

is interpreted as:

```text
Year: 2026
Month: 12
Day: 05
```

If the user enters a date in an unsupported format, Python raises a `ValueError`.

### 5. Calculating the Difference

This is the mathematical core of the application.

```python
delta = date2 - date1

rdelta = relativedelta(date2, date1)
```

There are two different calculations here.

**A. Using datetime subtraction**

```python
delta = date2 - date1
```

This produces a `timedelta` object representing the difference between the two dates, primarily in days and seconds.

For example:

```python
delta.days
```

returns the total number of days between the dates.

In the current program, `delta` is calculated but never used afterward.

**B. Using relativedelta**

```python
rdelta = relativedelta(date2, date1)
```

This calculates the calendar difference between the two dates.

It is particularly useful because months have different lengths and years can contain 366 days.

The result can be separated into:

```python
years = rdelta.years
months = rdelta.months
days = rdelta.days
```

Each attribute retrieves a different component of the calendar difference.

For example:

```text
First date:  2020-01-01
Second date: 2023-03-15

Years:  3
Months: 2
Days:   14
```

### 6. Displaying the Result

```python
result_label.config(
    text=f"The difference is: {years} years, {months} months, and {days} days."
)
```

The `.config()` method updates the properties of an existing GUI widget.

Here, it changes the text displayed by `result_label`.

The `f` before the string indicates an f-string (formatted string literal).

F-strings allow Python variables to be inserted directly into text using curly braces.

For example:

```python
years = 3
months = 2
days = 14

print(f"{years} years, {months} months, and {days} days.")
```

Output:

```text
3 years, 2 months, and 14 days.
```

### 7. Handling Errors

```python
except ValueError:
    result_label.config(
        text="Invalid date format. Use YYYY-MM-DD."
    )

except Exception as e:
    result_label.config(
        text=f"An error occurred: {e}"
    )
```

The application uses exception handling to prevent invalid input from crashing the program.

**ValueError**

This error occurs when Python cannot convert the entered text into a valid date using the specified format.

Examples:

```text
12/05/2026
2026-15-05
Hello World
```

The application displays an error message asking the user to follow the correct format.

**Exception**

This catches other unexpected exceptions and displays their error message.

The variable `e` contains information about the exception.

This is useful for troubleshooting and debugging.

---

## 🖥 Creating the GUI

The graphical interface is constructed using Tkinter and ttk widgets.

### 8. Creating the Main Window

```python
root = tk.Tk()
root.title("Date Difference Calculator")
root.geometry("350x250")
root.resizable(False, False)
```

Each instruction configures the main application window.

| Instruction | Function |
|---|---|
| `tk.Tk()` | Creates the main window. |
| `.title()` | Sets the window title. |
| `.geometry()` | Defines the window dimensions. |
| `.resizable(False, False)` | Prevents horizontal and vertical resizing. |

The application window measures 350 pixels wide and 250 pixels high.

### 9. Applying the Interface Style

```python
style = ttk.Style()
style.theme_use('clam')
```

The `ttk.Style()` object controls the visual appearance of themed widgets.

The `clam` theme changes the appearance of the interface components.

Other available themes may include:

- `alt`
- `default`
- `classic`

Available themes depend on the operating system and Tk installation.

### 10. Creating Labels and Input Fields

**First date:**

```python
date1_label = ttk.Label(
    root,
    text="Enter first date (YYYY-MM-DD):"
)

date1_label.pack(pady=5)

date1_entry = ttk.Entry(root, width=20)
date1_entry.pack(pady=5)
```

**Second date:**

```python
date2_label = ttk.Label(
    root,
    text="Enter second date (YYYY-MM-DD):"
)

date2_label.pack(pady=5)

date2_entry = ttk.Entry(root, width=20)
date2_entry.pack(pady=5)
```

The `ttk.Label()` widget displays text.

The `ttk.Entry()` widget creates an input field where users can type information.

The `.pack()` method positions widgets inside the window.

The `pady=5` argument adds vertical spacing around each widget.

### 11. Creating the Calculate Button

```python
calculate_button = ttk.Button(
    root,
    text="Calculate",
    command=calculate_date_difference
)

calculate_button.pack(pady=10)
```

The button allows the user to execute the calculation.

The most important parameter is:

```python
command=calculate_date_difference
```

This connects the button to the calculation function.

Notice that the function name does not have parentheses.

This is intentional: Tkinter needs the function reference so it can execute the function when the button is clicked.

### 12. Creating the Result Label

```python
result_label = ttk.Label(root, text="")
result_label.pack(pady=10)
```

This label initially displays an empty string.

After the user clicks Calculate, the application updates this widget with either the calculation result or an error message.

### 13. Running the Application

```python
root.mainloop()
```

This is the main event loop of the application.

It keeps the window open and listens for user interactions.

For example:

- Clicking the Calculate button.
- Entering information into the input fields.
- Interacting with the application window.

Without `mainloop()`, the GUI would not remain active to process user interactions.

---

## 🔄 Program Execution Flow

The following diagram illustrates how the application works from beginning to end.

```mermaid
flowchart TD
    A([Start Application]) --> B[Import Libraries]
    B --> C[Create Main Window]
    C --> D[Create Labels and Input Fields]
    D --> E[Create Calculate Button]
    E --> F[Wait for User Input]
    F --> G[User Clicks Calculate]
    G --> H[Retrieve Both Dates]
    H --> I[Convert Strings into Dates]
    I --> J{Are Dates Valid?}
    J -->|No| K[Display Error Message]
    K --> F
    J -->|Yes| L[Calculate relativedelta]
    L --> M[Extract Years, Months and Days]
    M --> N[Display Result]
    N --> F
```

**How to read the diagram:**

1. The application starts and initializes its libraries.
2. Tkinter creates the graphical interface.
3. The application waits for the user to enter two dates.
4. Clicking Calculate triggers the function.
5. Python validates and converts the dates.
6. If the dates are valid, the difference is calculated.
7. The result appears in the GUI.
8. If the dates are invalid, an error message appears instead.

---

## 🧩 GUI Components Explained

The application contains five primary graphical components.

| Component | Tkinter Widget | Responsibility |
|---|---|---|
| Main window | `tk.Tk()` | Holds all interface elements. |
| Date labels | `ttk.Label()` | Describes the required input. |
| Date inputs | `ttk.Entry()` | Receives the dates. |
| Calculate button | `ttk.Button()` | Executes the calculation. |
| Result label | `ttk.Label()` | Displays the result or an error. |

---

## ⚙️ Installation and Execution

### Requirements

- Python 3.x
- Tkinter
- python-dateutil

### Step 1: Install python-dateutil

Open your terminal or command prompt and execute:

```bash
pip install python-dateutil
```

Tkinter is included with many standard Python installations. On some Linux distributions, it may need to be installed separately.

### Step 2: Save the Python File

Save the source code as:

```text
date_difference_calculator.py
```

### Step 3: Execute the Application

Navigate to the directory containing the file and execute:

```bash
python date_difference_calculator.py
```

The Date Difference Calculator window should appear.

---

## 🧪 Example

**Input:**

```text
First Date:  2020-01-01
Second Date: 2023-03-15
```

**Calculation:**

```text
2023-03-15
-
2020-01-01
-----------------
3 years, 2 months, 14 days
```

**Application Output:**

```text
The difference is: 3 years, 2 months, and 14 days.
```

---

## 🎓 Python Concepts Learned

This project demonstrates several important programming concepts.

| Concept | Application in This Project |
|---|---|
| Imports | Loading external and standard libraries. |
| Functions | Organizing the calculation logic. |
| Variables | Storing dates and calculation results. |
| Strings | Receiving and formatting user input. |
| Type conversion | Converting strings into datetime objects. |
| Date arithmetic | Calculating the difference between dates. |
| Exception handling | Managing invalid input and unexpected errors. |
| GUI development | Building a desktop application with Tkinter. |
| Event-driven programming | Executing functions through button interactions. |
| Widget configuration | Updating the interface dynamically. |

---

## 🚀 Possible Improvements

The current application provides the essential functionality. However, it can be expanded with additional features:

- **Automatic date validation:** Prevent users from entering unsupported date formats.
- **Date picker:** Allow users to select dates from a calendar.
- **Date order handling:** Automatically calculate the difference regardless of which date comes first.
- **Total days:** Display the complete number of days alongside years, months, and days.
- **Improved interface:** Add a modern visual theme and better layout.
- **Input clearing:** Add a Reset button to clear both date fields.
- **Singular and plural handling:** Display "1 year" instead of "1 years

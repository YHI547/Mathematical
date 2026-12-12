# 🧮 Python Mathematical Calculator

A simple command-line mathematical calculator written in Python. This project is designed to perform common mathematical calculations quickly and efficiently without requiring users to spend time solving them manually.

It is mainly intended for basic and everyday calculations rather than complex mathematical problems. It can be useful for students, developers, and anyone who needs a lightweight tool for performing mathematical operations.

---

## ✨ Features

The project is divided into four main sections:

### 1. Calculator
- Addition (+)
- Subtraction (-)
- Multiplication (*)
- Division (/)
- Exponentiation (**)

### 2. Mathematical Operators
- **Delta:** Calculates the discriminant and real roots of quadratic equations.
- **Factorial:** Calculates the factorial of a non-negative integer.
- **Radical:** Calculates the square root of a number.
- **Percentage:** Calculates the percentage of one number relative to another.
- **Even or Odd:** Determines whether a number is even or odd.
- **Logarithm:** Calculates logarithms using a specified base.
- **Linear Equation:** Solves first-degree linear equations.

### 3. Geometry
Provides mathematical calculations for the following geometric shapes:
- Square
- Rectangle
- Triangle
- Circle

### 4. Trigonometry
- Converts degrees to radians.
- Converts radians to degrees.
- Calculates sine, cosine, tangent, and cotangent ratios based on the selected quadrant.
- Displays commonly used trigonometric values.

---

## ⚙️ Installation & Usage

**Note:** The following instructions are the same for Windows and Linux, as this project supports both operating systems.

Follow the steps below in the exact order, starting from Step 1.

### Step 1 — Clone the Repository

Open your terminal and run:

```bash
git clone https://github.com/YHI547/Mathematical.git
```

### Step 2 — Navigate to the Project Directory

After cloning the repository, enter the project directory:

```bash
cd Mathematical/
```

### Step 3 — Install the Required Dependencies

Run the following command to install the required external library:

```bash
pip install colorama
```

### Step 4 — Run the Program

After completing all the previous steps, start the program:

```bash
python main.py
```

**Important:** Make sure to complete all steps in order, from Step 1 to Step 4, before running the program.

---

## 📦 Required Libraries

The project uses the following Python modules:

```python
from colorama import Fore, Style
import time
import sys
import subprocess
import os
```

Most of these modules are part of Python's standard library and do not require separate installation.

Only `colorama` needs to be installed manually:

```bash
pip install colorama
```

---

## 📁 Project Structure

```text
Project/
│
├── main.py
├── calculator.py
│
├── mathematical_Operators/
│   ├── __init__.py
│   ├── delta.py
│   ├── factorial.py
│   ├── radical.py
│   ├── percentage.py
│   ├── evenorodd.py
│   ├── log.py
│   └── linear_equation.py
│
├── geometry/
│   ├── __init__.py
│   ├── square.py
│   ├── rectangle.py
│   ├── triangle.py
│   └── circle.py
│
└── Trigonometry/
    ├── __init__.py
    ├── degree_radian.py
    ├── tan_cot_sin_cos.py
    └── sctc.py
```

---

## 🛠️ Technologies Used

- **Python** — Main programming language.
- **Object-Oriented Programming (OOP)** — Used to organize mathematical operations into classes.
- **Colorama** — Used to add colors to terminal output.
- **Standard Python Libraries** — Used for mathematical operations, terminal management, and program execution.

---

## 💻 Compatibility

- Windows
- Linux
- Termux

---

## 🎯 Project Purpose

The main goal of this project is to provide a lightweight and easy-to-use mathematical tool for performing common calculations.

It focuses on simplicity, quick results, and organizing different mathematical operations into separate modules.

---

## 👨‍💻 Author

Developed as a personal Python project to practice programming, object-oriented design, and mathematical problem-solving.

---

### My Social Network

https://t.me/+vRN15nyqicQ2MTlk

---













# 🧮 Calculator Project

A simple command-line calculator written in Python. It can add, subtract, multiply and divide, and it lets you keep calculating with your last result, just like a real pocket calculator.

---

## ✨ Features

- ➕ Addition, ➖ subtraction, ✖️ multiplication and ➗ division
- 🔁 Keep going with your previous result, or start a fresh calculation
- 🎨 A fun ASCII art calculator logo when the program starts
- 🐍 Pure Python, no extra libraries to install

---

## 📋 Requirements

- [Python 3](https://www.python.org/downloads/) (version 3.6 or newer)

---

## 🚀 How to Run

1. **Clone the repository**

   ```bash
   git clone https://github.com/aboodhasanain/Calculator-Project.git
   ```

2. **Go into the project folder**

   ```bash
   cd Calculator-Project
   ```

3. **Start the calculator**

   ```bash
   python main.py
   ```

   > On macOS or Linux you may need to type `python3 main.py` instead.

---

## 🕹️ How to Use

1. Enter the **first number**.
2. Pick an **operation**: `+`, `-`, `*` or `/`.
3. Enter the **next number**.
4. The calculator shows the result.
5. Then choose what to do next:
   - Type **`y`** to keep calculating with the result.
   - Type **`n`** to start a brand-new calculation.

---

## 💻 Example

```text
What's the first number?: 5
+
-
*
/
Pick an operation: +
What's the next number?: 3
5 + 3 = 8
Type 'y' to continue calculating with 8, or type 'n' to start a new calculation: y
+
-
*
/
Pick an operation: *
What's the next number?: 2
8 * 2 = 16
Type 'y' to continue calculating with 16, or type 'n' to start a new calculation: n
What's the first number?:
```

---

## 📁 Project Structure

```text
Calculator-Project/
├── main.py     # The calculator: math functions and the main program loop
├── art.py      # The ASCII art logo shown at startup
└── README.md   # You are reading it 🙂
```

---

## 💡 Good to Know

- Enter **whole numbers** only (for example `7`, not `7.5`).
- Division always gives a decimal result (for example `16 / 4 = 4.0`).
- You can't divide by zero.
- To exit the calculator at any time, press **`Ctrl + C`**.

---

## 👤 Author

Made by [aboodhasanain](https://github.com/aboodhasanain).

# Encapsulation in Python

Encapsulation is one of the four fundamental concepts of Object-Oriented Programming (OOP).  
It refers to restricting access to certain components of an object to protect the data from accidental modification.

---

## 🔍 Example Explanation

This project demonstrates encapsulation using a **BankAccount** class.

### Key Concepts:
- **Private Variables:** Defined using double underscores (`__balance`).
- **Public Methods:** Control access to private data (e.g., `deposit`, `withdraw`, `get_balance`).
- **Data Protection:** Private variables cannot be accessed directly outside the class.

---

## 🧠 How It Works

1. A bank account object is created with an initial balance.
2. The balance can only be modified through controlled methods like `deposit()` or `withdraw()`.
3. Direct access to the private variable `__balance` is restricted.

---

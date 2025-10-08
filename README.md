# GF(2) Multiplier

This project implements **polynomial multiplication over the Galois Field GF(2)** — a core concept in error correction, cryptography, and digital communications.

---

## Motivation

During my **internship**, I frequently worked with binary field (GF(2)) operations for polynomial-based tasks.  
Manually calculating these multiplications was repetitive and time-consuming,  
so I built this tool to **automate and verify GF(2) multiplication results**.

---

## Features
- Performs **bitwise polynomial multiplication** in GF(2)
- Uses custom logic for binary addition and shifting
- Simple and extendable for future GF(2) arithmetic operations

---

## ️ How It Works

Each polynomial is represented as a list of bits:  
For example, `[1, 0, 1, 1]` → \( x^3 + x + 1 \)

Addition in GF(2) follows XOR logic:  
1 + 1 = 0, 1 + 0 = 1, 0 + 0 = 0

---

## Example
```python
from main import gf2_multiplier

a = [1, 1, 1]   # x² + x + 1
b = [1, 1]      # x + 1

print(gf2_multiplier(a, b))

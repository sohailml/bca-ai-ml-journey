

# 🚀 Day 95 — AI/ML Learning Journey

📅 **Date:** 30 November 2026  
🎯 **Main Focus:** NumPy Day 7 + Andrew Ng Week 1 Revision  
📚 **Learning Sources:** Chai aur Code — Hitesh Choudhary Sir | Andrew Ng — Supervised Machine Learning

---

## 🔢 NumPy — Day 7

Aaj NumPy mein **Vector Operations** ke baare mein padha aur different mathematical operations ko NumPy ke through perform karna seekha.

### 1. Vector Addition

Do vectors ko add karne ke liye simple `+` operator use kar sakte hain.

```python
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

result = a + b

print(result)
# [5 7 9]
```

### 2. Vector Multiplication

Element-wise multiplication ke liye `*` operator use hota hai.

```python
result = a * b

print(result)
# [4 10 18]
```

### 3. Dot Product

Do vectors ka dot product calculate karne ke liye `np.dot()` use hota hai.

```python
result = np.dot(a, b)

print(result)
# 32
```

### 4. Vector Magnitude

Vector ki magnitude (length) calculate karne ke liye `np.linalg.norm()` use hota hai.

```python
vector = np.array([3, 4])

magnitude = np.linalg.norm(vector)

print(magnitude)
# 5.0
```

### 5. Angle Between Vectors

Do vectors ke beech angle calculate karne ke liye `np.arccos()` ka concept padha.

Dot product formula:

\[
\cos(\theta)=\frac{a\cdot b}{\|a\|\|b\|}
\]

Python implementation:

```python
cos_theta = np.dot(a, b) / (
    np.linalg.norm(a) * np.linalg.norm(b)
)

angle = np.arccos(np.clip(cos_theta, -1, 1))
```

`np.arccos()` radians mein angle return karta hai.

### 6. Vectorization

Vectorization ka concept samjha: Python loops ki jagah NumPy operations use karke arrays par calculations efficiently perform karna.

### 7. Broadcasting

Broadcasting ke through compatible shapes wale arrays par operations perform kar sakte hain, bina manually arrays ko repeat kiye.

Aaj in dono concepts ka basic overview liya.

---

## 🎓 Andrew Ng — Week 1 Revision

Aaj Andrew Ng ke Machine Learning course mein previous concepts ka revision aur Python practice ki.

### Revision Completed

- Day 3 — Model Representation and Prediction
- Day 4 — Cost Function

Saath hi Andrew Ng ke previous Day 5 aur Day 6 ke concepts bhi revise kiye.

### 1. Model Prediction — `practice.py`

Linear Regression ka model function practice kiya.

Formula:

\[
f_{w,b}(x)=wx+b
\]

Code:

```python
import numpy as np

x = np.array([1.0, 2.0])
y = np.array([300, 500])

def model_output(w, b):
    m = x.shape[0]
    f_wb = np.zeros(m)

    for i in range(m):
        f_wb[i] = w * x[i] + b

    return f_wb

print(model_output(200, 100))
```

**Output:**

```python
[300. 500.]
```

Is function mein har training example ke liye prediction calculate ki.

### 2. Cost Function — `practice.py`

Linear Regression mein prediction aur actual values ke beech error measure karne ke liye Cost Function use hota hai.

Formula:

\[
J(w,b)=\frac{1}{2m}\sum_{i=0}^{m-1}(f_{w,b}(x_i)-y_i)^2
\]

Code:

```python
def compute_cost(x, y, w, b):
    m = x.shape[0]
    cost_sum = 0

    for i in range(m):
        f_wb = w * x[i] + b
        cost = (f_wb - y[i]) ** 2
        cost_sum = cost_sum + cost

    total_cost = (1 / (2 * m)) * cost_sum

    return total_cost

print(compute_cost(x, y, 200, 100))
```

**Output:**

```python
0.0
```

Is example mein `w = 200` aur `b = 100` use kiya. Dono predictions actual values ke equal hain, isliye cost zero aayi.

**Important understanding:**

- `model_output()` — Model predictions calculate karta hai.
- `compute_cost()` — Predictions aur actual values ke beech cost calculate karta hai.
- Lower cost generally better model fit indicate karti hai.

---

## 📅 Upcoming Learning Plan

### 1 December 2026 — Tuesday

- NumPy ki learning continue karunga.
- NumPy ke remaining concepts aur practice par focus rahega.

### 2 December 2026 — Wednesday

- Andrew Ng Week 1 revision complete karne ke baad Week 2 start karunga.
- Multiple Linear Regression ke concepts seekhna start karunga.

## 💡 Today's Reflection

Aaj ka din important tha because maine apni learning journey ko dobara properly resume kiya.

NumPy mein vector operations aur broadcasting jaise mathematical concepts seekhe. Andrew Ng course mein Week 1 ke important concepts revise kiye aur unhe Python code mein implement karke practice bhi ki.

Mera focus course ko jaldi complete karna nahi, balki har concept ko practically understand karna hai.

**Day 95 Completed!** 🚀


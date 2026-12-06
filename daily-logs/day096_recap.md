

# 🚀 Day 96 — AI/ML Learning Journey

📅 **Date:** 1 December 2026  
🎯 **Main Focus:** NumPy Day 8 — Saving & Loading Arrays  
📚 **Learning Source:** Chai aur Code — Hitesh Choudhary Sir

## 🔢 NumPy — Day 8

Aaj NumPy course ka final day tha. Is session mein arrays ko files mein save aur load karna seekha.

### 1. Saving Arrays

NumPy array ko `.npy` file mein save karne ke liye `np.save()` use hota hai.

```python
np.save("array1.npy", array1)
```

Iska use array data ko file mein permanently store karne ke liye hota hai, taaki future mein dobara use kar sakein.

### 2. Loading Arrays

Saved `.npy` file ko load karne ke liye `np.load()` use hota hai.

```python
loaded_array = np.load("array1.npy")
```

Isse previously saved array dobara memory mein load ho jaata hai.

### 3. Practical Implementation — NumPy Logo Visualization

Aaj ek practical example bhi implement kiya, jisme NumPy logo ko `.npy` file se load karke Matplotlib ki help se display kiya.

Uske baad array operations ka use karke logo ka inverted version bhi create kiya.

```python
try:
    logo = np.load("numpy-logo.npy")

    # Display original logo
    plt.figure(figsize=(10, 5))

    plt.subplot(121)
    plt.imshow(logo)
    plt.title("NumPy Logo")
    plt.grid(False)

    # Invert image values
    dark_logo = 1 - logo

    plt.subplot(122)
    plt.imshow(dark_logo)
    plt.title("Dark Logo of NumPy")
    plt.grid(False)

except FileNotFoundError:
    print("NumPy logo file not found")
```

**Concepts understood:**

- `np.load()` — Saved NumPy file load karna.
- `plt.figure()` — Figure ka size set karna.
- `plt.subplot(121)` — First subplot create karna.
- `plt.subplot(122)` — Second subplot create karna.
- `plt.imshow()` — Array ko image ke form mein display karna.
- `1 - logo` — Normalized image values ko invert karna.
- `plt.grid(False)` — Image display mein grid hide karna.
- `try-except` — File missing hone par error handle karna.

### 4. Image as NumPy Array

Aaj practically samjha ki images ko NumPy arrays ke form mein represent aur process kiya ja sakta hai.

Image ke pixel values array mein store hote hain. Un values par mathematical operations perform karke image ko modify bhi kar sakte hain.

---

## 🏆 NumPy Course Completed!

<badge color="success">Course Completed</badge>

Aaj NumPy ke Day 8 ke saath Chai aur Code ka NumPy course complete ho gaya.

Ab roadmap ke according next step hai independent practice, taaki saare concepts ki understanding aur strong ho.

## 📅 Upcoming Learning Plan

### 2 December 2026 — Wednesday

**NumPy Practice + Andrew Ng Revision**

- NumPy ke previously learned concepts ki practice.
- Arrays, indexing, slicing aur vector operations revise karna.
- Saving and loading arrays practice karna.
- Andrew Ng Week 1 ke concepts revise karna.
- Week 2 start karne ki preparation.

### Next Step — Andrew Ng Week 2

NumPy practice aur Week 1 revision ke baad Andrew Ng course ka Week 2 start karunga.

---

## 💡 Today's Reflection

Aaj meri AI/ML learning journey ka ek important milestone complete hua. NumPy course finish karna ek achhi achievement hai, lekin ab asli focus concepts ko independently implement karne par rahega.

Abhi directly next library ya topic par jump nahi karunga. Pehle NumPy practice karunga, phir Andrew Ng ke Machine Learning course mein Week 2 continue karunga.

**Day 96 Completed — NumPy Course Successfully Finished!** 🎉


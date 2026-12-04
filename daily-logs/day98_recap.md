

# 🚀 Day 98 — AI/ML Learning Journey

📅 **Date:** 3 December 2026  
🎯 **Main Focus:** Multiple Variable Gradient Descent + NumPy Lab  
📚 **Learning Source:** Andrew Ng — Supervised Machine Learning: Regression and Classification

## 🎓 Andrew Ng — Week 2

### 1. Multiple Variable Gradient Descent

Aaj Multiple Linear Regression mein Gradient Descent ka concept padha, jisme multiple features aur parameters ke liye model ko optimize karna seekha.

Multiple Linear Regression ka model:

$$
f_{\vec{w},b}(\vec{x}) =
w_1x_1+w_2x_2+\cdots+w_nx_n+b
$$

Jahan:
- $$\(x_1,x_2,\ldots,x_n\)$$ — Input features
- $$\(w_1,w_2,\ldots,w_n\)$$ — Features ke weights
- \(b\) — Bias
- $$\(f_{\vec{w},b}(\vec{x})\)$$ — Model prediction

### 2. Cost Function

Multiple features ke case mein bhi Cost Function ka objective actual values aur predictions ke beech error ko measure karna hai.

$$
J(\vec{w},b)=
\frac{1}{2m}
\sum_{i=1}^{m}
\left(f_{\vec{w},b}(\vec{x}^{(i)})-y^{(i)}\right)^2
$$

Cost Function ko minimize karke model ke weights aur bias ko optimize karte hain.

### 3. Gradient Descent Update

Multiple parameters ke liye Gradient Descent har weight aur bias ko update karta hai.

$$
w_j := w_j-\alpha\frac{\partial J(\vec{w},b)}{\partial w_j}
$$

$$
b := b-\alpha\frac{\partial J(\vec{w},b)}{\partial b}
$$

Yahan:

- $$\(\alpha\)$$ — Learning Rate
- $$\(\frac{\partial J}{\partial w_j}\)$$ — Weight ke respect mein partial derivative
- $$\(\frac{\partial J}{\partial b}\)$$ — Bias ke respect mein partial derivative

**Important Concept:** Har parameter ko uske corresponding gradient ke according update kiya jaata hai. Sabhi updates ek iteration mein simultaneously perform hote hain.

## 🧪 Lab — NumPy Basics

Aaj lab mein NumPy ke basic concepts ko practice kiya.

Topics:
- NumPy Array
- Array Shape
- Indexing and Slicing
- Reshape
- Dot Product

In concepts ka use Multiple Linear Regression mein vector operations aur calculations perform karne ke liye hota hai.

## 📘 Next Topic — Feature Scaling

Aaj Feature Scaling ke next concept ka introduction mila.

Feature Scaling ka purpose different features ki values ko comparable ranges mein lana hai.

Example:

| Feature | Example Value |
|---|---:|
| House Size | 1500 |
| Bedrooms | 3 |
| House Age | 10 |

Features ki ranges bahut different hone par Gradient Descent ko optimize karna difficult ya slow ho sakta hai.

Feature Scaling se model ki optimization process improve ho sakti hai.

## 💡 Today's Reflection

Aaj Multiple Variable Gradient Descent ka concept seekha aur NumPy lab mein basic array operations practice ki.

Ab Machine Learning mein multiple features, weights aur gradients ke saath model optimization ki understanding develop ho rahi hai.

Next session mein Feature Scaling ke different methods aur unke practical applications seekhunga.

**Day 98 Completed!** 🚀


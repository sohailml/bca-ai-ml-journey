# 📊 C Programming - Unit 7: Arrays Part 1

> **Course:** BCA - Semester 1  
> **Topic:** One Dimensional Arrays, Declaration, Initialization, Passing to Functions

---

## 📑 Table of Contents
1. [Introduction to Arrays](#-1-introduction-to-arrays)
2. [One Dimensional Arrays (1D)](#-2-one-dimensional-arrays-1d)
3. [Array Declaration & Initialization](#-3-array-declaration--initialization)
4. [Accessing Array Elements & Looping](#-4-accessing-array-elements--looping)
5. [Memory Representation & Bounds](#-5-memory-representation--bounds)
6. [Passing Arrays to Functions](#-6-passing-arrays-to-functions)
7. [Important Programs (PDF)](#-7-important-programs-pdf)
8. [Array vs Pointer (Exam Important)](#-8-array-vs-pointer-exam-important)
9. [Strings as Character Arrays (Extra Topic)](#-9-strings-as-character-arrays-extra-topic)
10. [2D Arrays - Quick Intro (Extra Topic)](#-10-2d-arrays---quick-intro-extra-topic)
11. [Common Errors & Best Practices](#-11-common-errors--best-practices)
12. [Summary, Cheat Sheet & Q&A](#-12-summary-cheat-sheet--qa)

---

## 📌 1. Introduction to Arrays

**Array kya hai?** Ek array **same data type** ke multiple values ka collection hai, jinko ek hi naam se access kiya jata hai.

*   **Kyun use karte hain?** Jab humein ek saath bahut saare data items process karne hote hain (jaise 100 students ke marks), toh alag-alag variables banane ke bajaye ek array use karte hain.
*   **Fayda:** Looping aur arithmetic operations group of data par easily apply ho jate hain.
*   **Types:** One-Dimensional (1D) aur Two-Dimensional (2D). Is unit mein hum 1D arrays padhenge.

**Objectives:**
*   1D array declare, initialize aur process karna.
*   Array ko function mein pass karna.
*   Array initialization with declaration aur loops.

---

## 📏 2. One Dimensional Arrays (1D)

**Declaration:**
```c
int a[10];
```
*   Ye ek array `a` declare karta hai jisme **10 elements** hain, har element `int` type ka hai.
*   Array ek variable hai jo **more than one value** hold kar sakta hai.
*   Array ko mathematics ke **vector** ya **matrix** ki tarah samajh sakte hain.

**Memory Representation (Diagram):**

| a[0] | a[1] | a[2] | a[3] | a[4] | a[5] | a[6] | a[7] | a[8] | a[9] |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |

> [!IMPORTANT]
> **Zero-Based Indexing:** C mein array ki indexing **0 se shuru** hoti hai. 10 elements wale array ka pehla element `a[0]` hai aur last element `a[9]` hai. **`a[10]` exist nahi karta!**

---

## 📝 3. Array Declaration & Initialization

### 3.1 Declaration Rules
```c
int a[10];          // 10 integers
float b[5];         // 5 floats
char c[20];         // 20 characters
double d[100];      // 100 doubles
```

### 3.2 Initialization Methods

#### Method 1: Initialization with Declaration
```c
int a[5] = {10, 20, 30, 40, 50};
```
*   Yahan `a[0]=10`, `a[1]=20`, `a[2]=30`, `a[3]=40`, `a[4]=50`.

#### Method 2: Partial Initialization
```c
int a[5] = {10, 20};
```
*   `a[0]=10`, `a[1]=20`, baaki elements (`a[2]`, `a[3]`, `a[4]`) **automatically 0** ho jate hain.

#### Method 3: Size Omitted (Compiler khud decide karega)
```c
int a[] = {1, 2, 3, 4, 5};
```
*   Compiler array ka size **5** maan lega.

#### Method 4: Initialization Using Loops (Sabse Common)
```c
int a[10], i;
for(i = 0; i < 10; i++) {
    a[i] = 0;   // Sab elements 0 ho jayenge
}
```
*   Ye loop saare 10 elements ko 0 set kar deta hai.

#### Method 5: User Input se Initialization
```c
int a[10], i;
for(i = 0; i < 10; i++) {
    scanf("%d", &a[i]);
}
```

> [!WARNING]
> **Array Assignment Allowed Nahi Hai:**
> ```c
> a = 0;      // WRONG (saare elements 0 nahi ho sakte ek saath)
> b = a;      // WRONG (ek array ko dusre mein assign nahi kar sakte)
> ```
> **Sahi Tarika:** Ek-ek karke copy karo.
> ```c
> for(i = 0; i < 10; i++)
>     b[i] = a[i];
> ```

---

## 🔁 4. Accessing Array Elements & Looping

**Accessing:** `a[0] = 10;` (subscripted array reference)
*   Subscript **constant** (0, 1) ya **integral expression** (i, i+1, 2*i) ho sakta hai.
*   Subscripted array reference assignment operator ke **dono taraf** aa sakta hai:
    ```c
    a[2] = a[0] + a[1];
    ```

**Looping Over Arrays:**
```c
int i;
for(i = 0; i < 10; i++) {
    a[i] = 0;   // Har element ko 0 karo
}
```

**Dynamic Size Tracking (PDF Concept):**
```c
int na;  // number of elements currently in use
for(i = 0; i < na; i++) {
    printf("%d\n", a[i]);
}
```
*   Kabhi kabhi array bada hota hai par sirf kuch elements use hote hain. Tab `na` variable se track karte hain.

---

## 🧠 5. Memory Representation & Bounds

### 5.1 Contiguous Memory
Array ke elements memory mein **contiguous (lagatar)** store hote hain.
*   Agar `int` 2 bytes ka hai, toh `a[0]` address `1000` par hai, toh `a[1]` `1002` par, `a[2]` `1004` par, etc.

### 5.2 Bounds Checking (Sabse Important Exam Topic)
*   **C mein array bounds checking NAHI hoti.**
*   `int a[10];` mein `a[10]`, `a[11]`, `a[-1]` access karna **undefined behavior** hai. Ye compile error nahi dega, par runtime par crash ya garbage value de sakta hai.
*   **Topmost element:** `a[9]` (10 elements ke liye).

> [!WARNING]
> **Exam Trap:** `int a[10];` ke liye `a[10]` exist **nahi** karta. Valid indices: 0 to 9. Out-of-bounds access se bachna zaroori hai.

### 5.3 Size of Array
```c
int a[10];
printf("%d", sizeof(a));  // 10 * sizeof(int) = 20 (agar int 2 byte)
```

---

## 🔄 6. Passing Arrays to Functions

Array ko function mein pass karne ke liye **array ka naam** use karte hain (bina brackets ke). Formal parameter mein array declare karte hain with **empty square brackets**.

**Syntax:**
```c
// Function prototype
float average(int, float[]);

// Function call
avg = average(n, list);   // list aur n actual arguments

// Function definition
float average(int a, float x[]) {
    // x[] array hai
}
```

**Important Points:**
1.  Array name **by itself** pass hota hai (no brackets/subscripts).
2.  Formal argument mein **size specify nahi** karte (`float x[]`).
3.  Array **by reference** pass hota hai (address jata hai). Function mein array modify karne se original array modify hota hai.

### Program 2.2: Average of n Floating Point Numbers (PDF)

```c
#include <stdio.h>

int main() {
    int n, i;
    float avg;
    float list[100];
    
    float average(int, float[]);  // Function prototype
    
    printf("How many numbers: ");
    scanf("%d", &n);
    
    printf("Enter the numbers: ");
    for(i = 1; i <= n; i++)
        scanf("%f", &list[i]);
    
    avg = average(n, list);  // Function call (list and n are actual arguments)
    
    printf("Average = %f\n", avg);
    return 0;
}

float average(int a, float x[]) {
    float avg;
    float sum = 0;
    int i;
    for(i = 0; i < a; i++)
        sum = sum + x[i];
    avg = sum / a;
    return avg;
}
```

**Explanation:**
*   `list[100]` array declare kiya.
*   User se numbers input liye.
*   `average()` function ko array `list` aur count `n` pass kiya.
*   Function mein array ke elements ka sum nikala aur average calculate kiya.

---

## 🎲 7. Important Programs (PDF)

### Program 2.1: Dice Roll Simulation (rand() function)

```c
#include <stdio.h>
#include <stdlib.h>

main() {
    int i;
    int d1, d2;
    int a[13];  // Uses [2..12]
    
    // Initialize array to 0
    for(i = 2; i <= 12; i++)
        a[i] = 0;
    
    // Roll dice 100 times
    for(i = 0; i < 100; i++) {
        d1 = rand() % 6 + 1;  // Random 1-6
        d2 = rand() % 6 + 1;  // Random 1-6
        a[d1 + d2] = a[d1 + d2] + 1;  // Count sum
    }
    
    // Print counts
    for(i = 2; i <= 12; i++)
        printf("%d: %d\n", i, a[i]);
    
    return 0;
}
```

**Explanation:**
*   **`#include <stdlib.h>`**: `rand()` function ke liye zaroori hai.
*   **`rand()`**: Pseudo-random integer return karta hai.
*   **`rand() % 6 + 1`**: Random number 1 se 6 ke beech.
*   **`a[13]`**: Size 13 isliye taaki `a[12]` tak access ho sake (0 aur 1 waste ho jate hain).
*   **Logic**: Do dice ke sum (2-12) ko array index ki tarah use karke count badhaya.

**Output (Typical):** 7 sabse zyada, 2 aur 12 sabse kam.

---

## ⚖️ 8. Array vs Pointer (Exam Important)

Array aur pointer mein gehra rishta hai, par dono same nahi hain.

| Feature | Array | Pointer |
| :--- | :--- | :--- |
| **Definition** | Same type ke elements ka collection. | Ek variable jo address store karta hai. |
| **Memory** | Contiguous memory allocate hoti hai. | Ek address store karta hai (4/8 bytes). |
| **Size** | `sizeof(a)` = total size. | `sizeof(p)` = pointer ka size. |
| **Assignment** | `a = b;` illegal. | `p = q;` legal. |
| **Arithmetic** | `a++` illegal. | `p++` legal. |
| **Decay** | Array function mein pass hota hai toh pointer ban jata hai. | Pointer as it is pass hota hai. |

> [!NOTE]
> **Array Name is a Pointer:** Array ka naam apne aap mein **first element ka address** hota hai. Isliye `a` aur `&a[0]` same hote hain. `*(a + i)` aur `a[i]` equivalent hain.

---

## 🔤 9. Strings as Character Arrays (Extra Topic)

C mein string ek **character array** hoti hai jo `'\0'` (null character) se terminate hoti hai.

```c
char str[6] = {'H', 'e', 'l', 'l', 'o', '\0'};
// OR
char str[] = "Hello";
```

*   **String Functions (`<string.h>`):** `strlen()`, `strcpy()`, `strcat()`, `strcmp()`.
*   **Input:** `scanf("%s", str);` (space par ruk jata hai), `gets(str);` (unsafe), `fgets(str, size, stdin);` (safe).

---

## 🧊 10. 2D Arrays - Quick Intro (Extra Topic)

2D array ek **table/matrix** ki tarah hota hai.

**Declaration:**
```c
int a[3][4];  // 3 rows, 4 columns
```

**Initialization:**
```c
int a[2][3] = {
    {1, 2, 3},
    {4, 5, 6}
};
```

**Accessing:**
```c
a[0][0] = 10;  // First row, first column
```

> [!NOTE]
> 2D arrays ka detailed study Unit 8 mein aayega. Abhi ke liye basic idea rakhna.

---

## ⚠️ 11. Common Errors & Best Practices

| Error | Reason | Solution |
| :--- | :--- | :--- |
| `a = 0;` | Array ko ek saath assign nahi kar sakte. | Loop se har element set karo. |
| `b = a;` | Array copy nahi kar sakte. | Loop se copy karo. |
| `a[10]` (for `int a[10]`) | Out of bounds (valid: 0-9). | `a[9]` use karo. |
| `int a[n];` (n variable) | C99 se pehle size constant hona chahiye. | `#define N 10` ya `const int n = 10;` |
| `scanf("%s", &str);` | String ke liye `&` nahi lagta. | `scanf("%s", str);` |
| `scanf("%d", a[i]);` | Address chahiye. | `scanf("%d", &a[i]);` |

**Best Practices:**
1.  Array size hamesha **constant** rakho (ya `#define` use karo).
2.  Loops mein **`i < size`** use karo (`i <= size` nahi).
3.  Function mein array pass karte waqt **size bhi pass** karo.
4.  Out-of-bounds access se bacho.
5.  Strings ke liye `'\0'` ke liye **extra space** rakho.

---

## 📝 12. Summary, Cheat Sheet & Q&A

### 12.1 Summary
*   **Array:** Same type ke elements ka collection.
*   **Zero-based indexing:** `a[0]` se `a[n-1]` tak.
*   **Declaration:** `int a[10];`
*   **Initialization:** `{1,2,3}`, partial, loops, user input.
*   **No assignment:** `a = 0`, `b = a` illegal.
*   **No bounds checking:** `a[10]` access karna undefined behavior.
*   **Passing to function:** Array name (without brackets) pass hota hai; formal parameter mein `[]` empty.
*   **Array name is pointer:** `a` = `&a[0]`.

### 12.2 Cheat Sheet

```c
// Declaration
int a[10];

// Initialization
int a[5] = {1, 2, 3, 4, 5};
int a[5] = {1, 2};  // Remaining 0
int a[] = {1, 2, 3};  // Size auto

// Looping
for(i = 0; i < 10; i++)
    scanf("%d", &a[i]);

// Passing to function
float average(int n, float arr[]);

// Accessing
a[0] = 10;
printf("%d", a[0]);

// sizeof
sizeof(a);  // total bytes
```

### 12.3 Self-Assessment Questions (PDF Answers)
1.  **In C, an array subscript starts from ______.** `0`.
2.  **An array name is a pointer. (True/False)** True.
3.  **Will there be a compilation error for `c = a + b;`? (Yes/No)** Yes (array addition illegal).
4.  **Correct way to declare 1D array?** `(a) int array[10];`

### 12.4 Terminal Questions (PDF Solutions)

**Q1: 10 times summation of square of a number.**
```c
#include <stdio.h>
main() {
    int i = 0, sum = 0, x;
    printf("Enter a number: ");
    scanf("%d", &x);
    while(i < 10) {
        sum += x * x;
        i++;
    }
    printf("Sum = %d", sum);
}
```

**Q2: Loops for array processing (Golf scores example).**
```c
#include <stdio.h>
#define SIZE 10
#define PAR 72

int main(void) {
    int index, score[SIZE];
    int sum = 0;
    float average;
    
    printf("Enter %d golf scores:\n", SIZE);
    for(index = 0; index < SIZE; index++)
        scanf("%d", &score[index]);
    
    printf("The scores read in are as follows:\n");
    for(index = 0; index < SIZE; index++)
        printf("%5d", score[index]);
    printf("\n");
    
    for(index = 0; index < SIZE; index++)
        sum += score[index];
    
    average = (float) sum / SIZE;
    printf("Sum of scores = %d, average = %.2f\n", sum, average);
    printf("That's a handicap of %.0f.\n", average - PAR);
    return 0;
}
```

### 12.5 Exercises (PDF)

**1. Count vowels and consonants in a string:**
```c
#include <stdio.h>
int main() {
    char str[100];
    int i = 0, vowels = 0, consonants = 0;
    printf("Enter a string: ");
    gets(str);
    while(str[i] != '\0') {
        if(str[i]=='a'||str[i]=='e'||str[i]=='i'||str[i]=='o'||str[i]=='u'||
           str[i]=='A'||str[i]=='E'||str[i]=='I'||str[i]=='O'||str[i]=='U')
            vowels++;
        else if((str[i]>='a'&&str[i]<='z')||(str[i]>='A'&&str[i]<='Z'))
            consonants++;
        i++;
    }
    printf("Vowels: %d, Consonants: %d", vowels, consonants);
    return 0;
}
```

**2. Maximum element in array:**
```c
#include <stdio.h>
int main() {
    int a[100], n, i, max;
    printf("Enter size: ");
    scanf("%d", &n);
    for(i = 0; i < n; i++)
        scanf("%d", &a[i]);
    max = a[0];
    for(i = 1; i < n; i++)
        if(a[i] > max)
            max = a[i];
    printf("Maximum: %d", max);
    return 0;
}
```

**3. Reverse array elements:**
```c
#include <stdio.h>
int main() {
    int a[100], n, i, temp;
    printf("Enter size: ");
    scanf("%d", &n);
    for(i = 0; i < n; i++)
        scanf("%d", &a[i]);
    for(i = 0; i < n/2; i++) {
        temp = a[i];
        a[i] = a[n-1-i];
        a[n-1-i] = temp;
    }
    printf("Reversed array: ");
    for(i = 0; i < n; i++)
        printf("%d ", a[i]);
    return 0;
}
```

### 12.6 Extra Practice Questions (Exam Special)
1.  Write a program to find the second largest element in an array.
2.  Write a program to count how many elements are even and odd in an array.
3.  Write a program to merge two arrays.
4.  What is the difference between `a[10]` and `a[9]` for `int a[10]`?
5.  Explain why `a = b;` is illegal for arrays.

---
> **💡 Bhai ka Gyan:** Exam mein **Array Initialization (partial, complete)**, **Passing array to function (syntax, by reference)**, **Out-of-bounds access**, aur **Array vs Pointer** ke questions pakke aate hain. `sizeof` array aur `rand()` wala program bhi yaad rakhna. Exercises wale programs (max, reverse, vowels) practice kar lena, direct exam mein aate hain. All the best! 🚀

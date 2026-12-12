# 📊 C Programming - Unit 8: Array Part 2

> **Course:** BCA - Semester 1  
> **Topic:** Sorting Algorithms (Bubble, Selection, Insertion), Multidimensional Arrays (2D/3D)

---

## 📑 Table of Contents
1. [Introduction to Sorting](#-1-introduction-to-sorting)
2. [Bubble Sort](#-2-bubble-sort)
3. [Selection Sort](#-3-selection-sort)
4. [Insertion Sort](#-4-insertion-sort)
5. [Sorting Algorithms Comparison (Exam Important)](#-5-sorting-algorithms-comparison-exam-important)
6. [Multidimensional Arrays](#-6-multidimensional-arrays)
7. [2D Arrays (Matrix) - Complete](#-7-2d-arrays-matrix---complete)
8. [Passing 2D Arrays to Functions](#-8-passing-2d-arrays-to-functions)
9. [Memory Layout of Multidimensional Arrays](#-9-memory-layout-of-multidimensional-arrays)
10. [Extra Exam Topics (Matrix Multiplication, Transpose)](#-10-extra-exam-topics-matrix-multiplication-transpose)
11. [Summary, Cheat Sheet & Q&A](#-11-summary-cheat-sheet--qa)

---

## 📌 1. Introduction to Sorting

**Sorting kya hai?** Array ya list ke elements ko ek **specific order** (ascending ya descending) mein arrange karna.

**Applications of Sorting:**
*   Database systems (records sorting/indexing).
*   Operating systems (process scheduling, resource allocation).
*   Web applications (data display in UI).
*   Scientific computing (data analysis, visualization).

**3 Main Sorting Algorithms:**
1.  Bubble Sort
2.  Selection Sort
3.  Insertion Sort

---

## 🫧 2. Bubble Sort

**Definition:** Comparison-based algorithm jo adjacent elements ko compare karta hai aur agar wrong order mein hain toh swap karta hai. Ye process tab tak repeat hota hai jab tak array sorted na ho jaye.

*   **Naam kaise pada?** Smaller elements "bubble up" karte hain (beginning ki taraf), larger elements "sink down" karte hain (end ki taraf).
*   **Har iteration ke baad:** Largest unsorted element apni correct position par pahunch jata hai.

**Step-by-Step Working:**
1.  First element (index 0) se shuru karo.
2.  Adjacent elements compare karo.
3.  Agar current element > next element, toh swap karo.
4.  Array ke end tak repeat karo.
5.  First iteration ke baad, largest element end mein aa jayega.
6.  Remaining elements ke liye steps 1-5 repeat karo (last sorted element ko chhod kar).
7.  Jab tak koi swap na ho, repeat karo.

**Implementation:**
```c
void bubbleSort(int arr[], int n) {
    int i, j;
    for (i = 0; i < n-1; i++) {
        for (j = 0; j < n-i-1; j++) {
            if (arr[j] > arr[j+1]) {
                int temp = arr[j];
                arr[j] = arr[j+1];
                arr[j+1] = temp;
            }
        }
    }
}
```

**Example:**
```
Array: [5, 1, 4, 2, 8]
Pass 1: [1, 4, 2, 5, 8]  (5 aur 1 swap, 4 aur 2 swap, 5 aur 8 no swap)
Pass 2: [1, 2, 4, 5, 8]  (4 aur 2 swap)
Pass 3: [1, 2, 4, 5, 8]  (no swap - sorted)
```

> [!NOTE]
> **Optimization:** Agar kisi pass mein koi swap nahi hua, toh array already sorted hai, loop break kar do. Isse best case O(n) ho jata hai.

---

## 🎯 3. Selection Sort

**Definition:** Array ko 2 parts mein divide karta hai: **Sorted subarray** aur **Unsorted subarray**. Har iteration mein unsorted part se **smallest element** find karke sorted part ke first element se swap karta hai.

**Step-by-Step Working:**
1.  Array ke first element se iterate karo.
2.  Unsorted part mein **minimum element** find karo.
3.  Minimum element ko **first unsorted element** se swap karo.
4.  Sorted subarray ki boundary ek element aage badhao.
5.  Steps 2-4 repeat karo jab tak array sorted na ho.

**Implementation:**
```c
void selectionSort(int arr[], int n) {
    int i, j, min_idx;
    for (i = 0; i < n-1; i++) {
        min_idx = i;
        for (j = i+1; j < n; j++) {
            if (arr[j] < arr[min_idx]) {
                min_idx = j;
            }
        }
        // Swap minimum with first unsorted element
        int temp = arr[min_idx];
        arr[min_idx] = arr[i];
        arr[i] = temp;
    }
}
```

**Example:**
```
Array: [64, 25, 12, 22, 11]
Pass 1: [11, 25, 12, 22, 64]  (11 minimum, 64 se swap)
Pass 2: [11, 12, 25, 22, 64]  (12 minimum, 25 se swap)
Pass 3: [11, 12, 22, 25, 64]  (22 minimum, 25 se swap)
Pass 4: [11, 12, 22, 25, 64]  (sorted)
```

---

## 🎯 4. Insertion Sort

**Definition:** Ek-ek element leke sorted part mein **correct position** par insert karta hai. Jaise taash ke patte (playing cards) ko haath mein sort karte hain.

**Step-by-Step Working:**
1.  Second element (index 1) se iterate karo.
2.  Current element ko compare karo uske pehle wale sorted elements se.
3.  Agar current element chhota hai, toh bade elements ko right shift karo.
4.  Current element ko correct position par insert karo.
5.  Har element ke liye repeat karo.

**Implementation:**
```c
void insertionSort(int arr[], int n) {
    int i, key, j;
    for (i = 1; i < n; i++) {
        key = arr[i];
        j = i - 1;
        // Move elements greater than key to one position ahead
        while (j >= 0 && arr[j] > key) {
            arr[j + 1] = arr[j];
            j = j - 1;
        }
        arr[j + 1] = key;
    }
}
```

**Example:**
```
Array: [12, 11, 13, 5, 6]
i=1: key=11, [11, 12, 13, 5, 6]
i=2: key=13, [11, 12, 13, 5, 6]
i=3: key=5, [5, 11, 12, 13, 6]
i=4: key=6, [5, 6, 11, 12, 13]
```

> [!TIP]
> **Insertion Sort efficient hai:** Small datasets ya nearly sorted arrays ke liye. Large datasets ke liye inefficient hai.

---

## ⚖️ 5. Sorting Algorithms Comparison (Exam Important)

| Feature | Bubble Sort | Selection Sort | Insertion Sort |
| :--- | :--- | :--- | :--- |
| **Best Case** | O(n) (optimized) | O(n²) | O(n) |
| **Average Case** | O(n²) | O(n²) | O(n²) |
| **Worst Case** | O(n²) | O(n²) | O(n²) |
| **Space Complexity** | O(1) | O(1) | O(1) |
| **Stability** | Stable | Not Stable | Stable |
| **Swaps** | O(n²) | O(n) | O(n²) |
| **Method** | Exchange | Selection | Insertion |
| **When to Use** | Small data, educational | Small data, less swaps | Nearly sorted data |

> [!IMPORTANT]
> **Stability ka matlab:** Agar do elements equal hain, toh unka relative order preserve rehta hai. (e.g., [5a, 5b] sorted rahega [5a, 5b], [5b, 5a] nahi).

---

## 🧊 6. Multidimensional Arrays

**Definition:** Data ko more than one dimension mein store karna (matrices, tables, grids). C mein arrays of any dimension allowed hain.

**Declaration & Initialization:**
```c
// 2D Array (3x3)
int arr_2d[3][3] = {{0, 1, 2}, {3, 4, 5}, {6, 7, 8}};

// 3D Array (2x2x2)
int arr_3d[2][2][2] = {{{0, 1}, {2, 3}}, {{4, 5}, {6, 7}}};
```

**Accessing Elements:**
```c
printf("%d", arr_2d[1][2]);  // Output: 5
printf("%d", arr_3d[0][1][0]);  // Output: 2
```

---

## 📐 7. 2D Arrays (Matrix) - Complete

**Matrix Declaration:**
```c
int array[3][6];  // 3 rows, 6 columns
```

**Initialization:**
```c
int array[3][6] = {
    {4, 5, 6, 7, 8, 9},
    {1, 5, 6, 8, 2, 4},
    {0, 4, 4, 3, 1, 1}
};
```

**Accessing:**
```c
array[1][4] = -2;  // Row 1, Column 4
if (array[2][1] > 0) {
    printf("Element [2][1] is %d", array[2][1]);
}
```

> [!WARNING]
> **Zero-Based Indexing:** 2D arrays bhi 0 se start hote hain. `array[0][0]` se `array[2][5]` tak valid hain.

### Program: Matrix Addition (PDF)

```c
#include <stdio.h>

int main() {
    int a[5][5], b[5][5], c[5][5];
    int i, j, m, n;

    printf("Enter the order of matrices: ");
    scanf("%d %d", &m, &n);

    printf("Enter elements of A matrix:\n");
    for(i = 0; i < m; i++)
        for(j = 0; j < n; j++)
            scanf("%d", &a[i][j]);

    printf("Enter elements of B matrix:\n");
    for(i = 0; i < m; i++)
        for(j = 0; j < n; j++)
            scanf("%d", &b[i][j]);

    // Add matrices
    for(i = 0; i < m; i++)
        for(j = 0; j < n; j++)
            c[i][j] = a[i][j] + b[i][j];

    // Print result
    printf("The sum of matrices:\n");
    for(i = 0; i < m; i++) {
        for(j = 0; j < n; j++)
            printf("%d\t", c[i][j]);
        printf("\n");
    }

    return 0;
}
```

---

## 🔄 8. Passing 2D Arrays to Functions (Exam Important)

**Rule:** 2D array ko function mein pass karte waqt, **first subscript empty** chhod sakte hain, par **baaki saare subscripts specify karne padte hain**.

**Syntax:**
```c
// Function prototype
void process_array(int [][6]);

// Function definition
void process_array(int array[][6]) {
    // ...
}

// Function call
process_array(arr);
```

> [!IMPORTANT]
> **Kyun size specify karna padta hai?** Compiler ko row size pata hona chahiye taaki wo memory mein address calculate kar sake. `array[i][j]` ka address = `base + (i * columns + j) * sizeof(int)`.

---

## 💾 9. Memory Layout of Multidimensional Arrays

**Linear Storage:** Multi-dimensional arrays memory mein **linearly (contiguously)** store hote hain.

**Example:**
```c
int arr[3][3] = {{0, 1, 2}, {3, 4, 5}, {6, 7, 8}};
```

**Memory mein:**
```
[0, 1, 2, 3, 4, 5, 6, 7, 8]
```

*   Pehle first row ke elements (0, 1, 2), phir second row (3, 4, 5), phir third row (6, 7, 8).

**Row-Major Order:** C language **row-major** order use karti hai (row by row elements store hote hain).

**Fayda:**
*   Pointer arithmetic aur indexing se efficient access.
*   Cache-friendly memory access patterns (performance improve hoti hai).

**Formula (Address Calculation):**
```
Address of arr[i][j] = Base_Address + (i * Total_Columns + j) * Element_Size
```

---

## 🧮 10. Extra Exam Topics (Matrix Multiplication, Transpose)

> [!IMPORTANT]
> Ye topics PDF mein nahi hain, par exams mein 2D arrays ke saath pakke aate hain.

### 10.1 Matrix Multiplication

**Rule:** Do matrices multiply karne ke liye, pehli matrix ke columns = dusri matrix ke rows hone chahiye.

```c
#include <stdio.h>

int main() {
    int a[10][10], b[10][10], c[10][10];
    int m, n, p, q, i, j, k;

    printf("Enter rows and columns of A: ");
    scanf("%d %d", &m, &n);
    printf("Enter rows and columns of B: ");
    scanf("%d %d", &p, &q);

    if(n != p) {
        printf("Multiplication not possible!");
        return 1;
    }

    // Input A
    for(i = 0; i < m; i++)
        for(j = 0; j < n; j++)
            scanf("%d", &a[i][j]);

    // Input B
    for(i = 0; i < p; i++)
        for(j = 0; j < q; j++)
            scanf("%d", &b[i][j]);

    // Multiply
    for(i = 0; i < m; i++) {
        for(j = 0; j < q; j++) {
            c[i][j] = 0;
            for(k = 0; k < n; k++)
                c[i][j] += a[i][k] * b[k][j];
        }
    }

    // Print result
    for(i = 0; i < m; i++) {
        for(j = 0; j < q; j++)
            printf("%d\t", c[i][j]);
        printf("\n");
    }

    return 0;
}
```

### 10.2 Matrix Transpose

**Rule:** Rows ko columns mein aur columns ko rows mein convert karna.

```c
#include <stdio.h>

int main() {
    int a[10][10], transpose[10][10];
    int m, n, i, j;

    printf("Enter rows and columns: ");
    scanf("%d %d", &m, &n);

    for(i = 0; i < m; i++)
        for(j = 0; j < n; j++)
            scanf("%d", &a[i][j]);

    // Transpose
    for(i = 0; i < m; i++)
        for(j = 0; j < n; j++)
            transpose[j][i] = a[i][j];

    // Print transpose
    printf("Transpose:\n");
    for(i = 0; i < n; i++) {
        for(j = 0; j < m; j++)
            printf("%d\t", transpose[i][j]);
        printf("\n");
    }

    return 0;
}
```

---

## 📝 11. Summary, Cheat Sheet & Q&A

### 11.1 Summary
*   **Sorting:** Elements ko order mein arrange karna.
*   **Bubble Sort:** Adjacent compare + swap. O(n²).
*   **Selection Sort:** Minimum find + swap. O(n²).
*   **Insertion Sort:** Card jaisa insert. O(n²) but nearly sorted ke liye efficient.
*   **2D Arrays:** Matrix, memory mein row-major order.
*   **Passing 2D to function:** First subscript empty, baaki specify.
*   **Memory Layout:** Row by row contiguous.

### 11.2 Cheat Sheet

```markdown
| Algorithm | Best | Average | Worst | Stable | Method |
|-----------|------|---------|-------|--------|--------|
| Bubble | O(n) | O(n²) | O(n²) | Yes | Exchange |
| Selection | O(n²) | O(n²) | O(n²) | No | Selection |
| Insertion | O(n) | O(n²) | O(n²) | Yes | Insertion |

| 2D Array | Formula |
|----------|---------|
| Address | Base + (i*cols + j)*size |
| Passing | func(int arr[][COLS]) |
| Memory | Row-Major (row by row) |
```

### 11.3 Self-Assessment Questions (PDF Answers)
1.  **Which sorting algorithm repeatedly steps through list, compares adjacent, swaps if wrong?** (a) Bubble Sort.
2.  **Which divides list into sorted and unsorted parts?** (b) Selection Sort.
3.  **Which builds final sorted array one element at a time?** (c) Insertion Sort.
4.  **In 2D matrix, first subscript specifies number of ______.** Rows.
5.  **A 2D array is considered as an array of one-dimensional arrays. (True/False)** True.
6.  **How are multi-dimensional arrays stored in memory?** (b) Linearly.
7.  **In a 2D array, where are elements of each row stored?** (c) Contiguously.
8.  **3x3 2D array, how many contiguous memory locations?** (c) 9.

### 11.4 Terminal Questions (PDF Solutions)

**Q1: Write C program for Insertion Sort.**
```c
#include <stdio.h>

void insertionSort(int arr[], int n) {
    int i, key, j;
    for (i = 1; i < n; i++) {
        key = arr[i];
        j = i - 1;
        while (j >= 0 && arr[j] > key) {
            arr[j + 1] = arr[j];
            j = j - 1;
        }
        arr[j + 1] = key;
    }
}

int main() {
    int arr[] = {12, 11, 13, 5, 6};
    int n = sizeof(arr)/sizeof(arr[0]);
    
    printf("Original array: ");
    for (int i = 0; i < n; i++)
        printf("%d ", arr[i]);
    printf("\n");
    
    insertionSort(arr, n);
    
    printf("Sorted array: ");
    for (int i = 0; i < n; i++)
        printf("%d ", arr[i]);
    printf("\n");
    
    return 0;
}
```

**Q2: Memory layout of multi-dimensional arrays?**
*   *Ans:* Linear, contiguous, row-major order. Address formula: `Base + (i * cols + j) * size`.

**Q3: Bubble Sort vs Selection Sort vs Insertion Sort?**
*   *Ans:* Refer Section 5 (Comparison Table).

### 11.5 Extra Practice Questions (Exam Special)
1.  Write a program to sort an array in descending order using Bubble Sort.
2.  What is the difference between row-major and column-major order?
3.  Write a program to find the transpose of a 3x3 matrix.
4.  Write a program to multiply two 3x3 matrices.
5.  Why is Insertion Sort efficient for nearly sorted arrays?

---
> **💡 Bhai ka Gyan:** Exam mein **3 Sorting Algorithms (working + code)**, **Time Complexity Comparison**, aur **2D Array ka memory layout (Row-Major)** ke questions pakke aate hain. Matrix Addition, Multiplication, aur Transpose ke programs practice kar lena. Sorting algorithms ka stability wala concept bhi important hai. All the best! 🚀

# ⚙️ C Programming - Unit 11: Functions

> **Course:** BCA - Semester 1  
> **Topic:** Function Basics, Formal vs Actual Arguments, Call by Value, Function Prototypes, Return Statements

---

## 📑 Table of Contents
1. [Introduction & Objectives](#-1-introduction--objectives)
2. [Function Basics (Complete)](#-2-function-basics-complete)
3. [Function Definition & Syntax](#-3-function-definition--syntax)
4. [Calling a Function (Actual vs Formal Arguments)](#-4-calling-a-function-actual-vs-formal-arguments)
5. [Call by Value (Exam Important)](#-5-call-by-value-exam-important)
6. [Return Statement](#-6-return-statement)
7. [Function Prototypes (Exam Important)](#-7-function-prototypes-exam-important)
8. [Nested Function Calls](#-8-nested-function-calls)
9. [Extra Exam Topics (Recursion, Scope, Storage Classes, Call Stack)](#-9-extra-exam-topics-recursion-scope-storage-classes-call-stack)
10. [Summary, Cheat Sheet & Q&A](#-10-summary-cheat-sheet--qa)

---

## 📌 1. Introduction & Objectives

**Function kya hai?** Function ek **self-contained program segment** hai jo ek specific, well-defined task perform karta hai. Ise ek **"black box"** ki tarah samajh sakte hain—andar kya ho raha hai, bahar se zaroori nahi.

**Key Properties (PDF):**
1.  **Well-Defined Task:** Har function ka ek specific purpose hota hai.
2.  **Reusability:** Ek baar likho, baar-baar use karo (current program mein ya other programs mein).
3.  **Modularity:** Code ko chhote-chhote independent blocks mein divide karna.
4.  **Readability & Maintainability:** Code samajhna aur maintain karna aasan.
5.  **Information Hiding:** Internal details bahar se hide rehte hain.

**Har C program mein:**
*   Kam se kam ek function **main()** hona zaroori hai.
*   Program execution **main()** se shuru hoti hai.
*   Additional functions **main()** ke subordinate hote hain (aur ek dusre ke bhi).

**Objectives:**
*   Functions ki importance explain karna.
*   Formal arguments aur actual arguments ka concept implement karna.
*   Function declaration (prototypes) aur function definition explain karna.

---

## 🔧 2. Function Basics (Complete)

**Function ke 4 Main Components:**
1.  **Name:** Function ka naam (identifier).
2.  **Parameters (Formal Arguments):** Zero or more arguments jo information pass karte hain.
3.  **Body:** Actual instructions (statements) jo task perform karte hain.
4.  **Return Value:** Function ek value return kar sakta hai (specific type).

**General Syntax:**
```c
data-type name(data-type parameter1, data-type parameter2, ..., data-type parameterN)
{
    // Function body (statements)
    return value; // Optional
}
```

### 2.1 Example 11.1: `multbyfour()` Function

```c
int multbyfour(int x)
{
    int retval;
    retval = x * 4;
    return retval;
}
```

**Breakdown:**
*   **Return Type:** `int` (function int return karega).
*   **Function Name:** `multbyfour`.
*   **Parameter:** `int x` (ek argument, int type, named x).
*   **Body:** Local variable `retval` declaration + assignment + return statement.

> [!NOTE]
> **Parameter Name:** `x` sirf function ke andar use hota hai. Caller ko sirf ye batana hota hai ki ek `int` argument expected hai. Caller ko `x` ke naam ki zaroorat nahi.

**Shortened Version (Without `retval`):**
```c
int multbyfour(int x)
{
    return x * 4;
}
```
*   `return` statement directly expression return kar sakta hai. Local variable unnecessary hai.

---

## 📞 3. Function Definition & Syntax

### 3.1 Function Definition Structure

| Part | Description | Example |
| :--- | :--- | :--- |
| **Return Type** | Function kya type return karega | `int`, `float`, `char`, `void` |
| **Function Name** | Identifier (valid variable name) | `multbyfour`, `add`, `max` |
| **Parameter List** | Formal arguments (type + name) | `(int x, int y)` |
| **Function Body** | `{}` ke andar statements | `{ return x * y; }` |

### 3.2 Types of Functions

| Type | Return Value | Parameters | Example |
| :--- | :--- | :--- | :--- |
| **With Return, With Params** | Yes | Yes | `int add(int a, int b)` |
| **With Return, No Params** | Yes | No | `int getValue()` |
| **No Return (void), With Params** | No | Yes | `void printSum(int a, int b)` |
| **No Return (void), No Params** | No | No | `void greet()` |

---

## 📣 4. Calling a Function (Actual vs Formal Arguments)

**Function Call Syntax:**
```c
function_name(argument1, argument2, ...);
```

### 4.1 Actual vs Formal Arguments (Exam Important)

| Feature | Actual Arguments | Formal Arguments |
| :--- | :--- | :--- |
| **Kahan** | Function call mein | Function definition mein |
| **Example** | `multbyfour(5)` mein `5` | `int multbyfour(int x)` mein `x` |
| **Type** | Values/expressions | Variables (identifiers) |
| **Scope** | Caller ke context mein | Function ke andar |
| **Name** | Actual variable/expression | Formal parameter name |
| **Copy** | Value copy hoti hai (call by value) | Copy receive karta hai |

**Example:**
```c
// Function definition
int multbyfour(int x) {   // x = formal argument
    return x * 4;
}

// Function call
int result = multbyfour(5);  // 5 = actual argument
```

### 4.2 Skeletal Program (PDF)

```c
#include <stdio.h>
extern int multbyfour(int);  // Function prototype declaration

int main()
{
    int i, j;
    i = 5;
    j = multbyfour(i);  // Call with actual argument i
    printf("%d\n", j);
    return 0;
}
```

**Explanation:**
*   **`extern int multbyfour(int);`** → External function prototype declaration. Compiler ko batata hai ki `multbyfour` function kahin aur define hai.
*   **`j = multbyfour(i);`** → `i` ki value (5) function ko pass hoti hai. Function return value `j` mein assign hoti hai.
*   **`printf("%d\n", multbyfour(5));`** → Function call ko expression ke andar directly use kar sakte hain.

### 4.3 Argument Matching Rule

> [!IMPORTANT]
> **Rule:** Actual arguments must match formal arguments in **number** and **type**. Agar mismatch ho, toh compiler warning/error dega, ya unexpected behavior ho sakta hai.

**Valid:** `multbyfour(5)` (1 int argument)
**Invalid:** `multbyfour(5, 10)` (2 arguments, function expects 1)
**Invalid:** `multbyfour("hello")` (string argument, function expects int)

---

## 📋 5. Call by Value (Exam Important)

**Definition:** C mein functions **call by value** use karte hain. Iska matlab hai ki function ko actual arguments ki **copies** milti hain, original variables nahi.

**Example:**
```c
int multbyfour(int x)
{
    x = x * 4;  // x ki value change
    return x;
}

int main()
{
    int i = 5;
    int j = multbyfour(i);
    // i ki value still 5 (change nahi hui)
    // j ki value 20
    return 0;
}
```

**Explanation:**
*   `x` receives a **copy** of `i`'s value (5).
*   When `x` is modified inside the function, `i` remains unchanged.
*   Function return value `j` receives the result (20).

### 5.1 Exception: Arrays (Pass by Reference)

> [!WARNING]
> **Exception:** Jab argument ek **array** ho, toh function ko array ki copy nahi milti—function **original array** ko modify kar sakta hai.

**Reason:** Entire array copy karna expensive hai. Aur function ko caller ke array mein data write karne ki flexibility milti hai (more than one return value).

**Example:**
```c
void modifyArray(int arr[], int n) {
    arr[0] = 100;  // Original array modify ho jayega
}

int main() {
    int a[5] = {1, 2, 3, 4, 5};
    modifyArray(a, 5);
    printf("%d", a[0]);  // Output: 100
    return 0;
}
```

> [!NOTE]
> **Exam Important:** Call by value = copies. Arrays = pass by reference (original modify ho sakta hai). Ye C ka design decision hai.

---

## 🔙 6. Return Statement

**Syntax:**
```c
return expression;
```

**Purpose:**
1.  Function ko caller par wapas bhejta hai.
2.  Caller ko value return karta hai.

**Examples:**
```c
return x * 4;        // Expression return
return;              // Empty return (void function)
return (x + y);      // Parenthesized expression
```

### 6.1 Return Statement ki Rules

| Rule | Description |
| :--- | :--- |
| **Single Value** | Ek function ek hi value return kar sakta hai (direct return). |
| **Type Match** | Return value ka type function ke return type se match karna chahiye. |
| **Void Function** | `void` function value return nahi karta (empty `return;` use kar sakte hain). |
| **No Return** | Agar function mein return statement nahi hai, toh control wapas chala jata hai (no value). |
| **Early Return** | Multiple return statements ho sakte hain (different conditions mein). |

### 6.2 Example 11.2: `void` Function

```c
void max(int x, int y)
{
    int m;
    m = (x >= y) ? x : y;
    printf("The larger integer is = %d\n", m);
    return;  // Empty return (optional)
}
```

*   `void` return type → no value returned.
*   `return;` optional hai, par good practice.

> [!NOTE]
> **PDF ke according:** "The return statement can be absent altogether from a function definition, though this is generally regarded as a poor programming practice. Using an empty return statement (without the accompanying expressions) is recommended."

---

## 📜 7. Function Prototypes (Exam Important)

**Definition:** Function prototype ek **early declaration** hai jo compiler ko function ke baare mein batati hai—name, parameters, aur return type—before the actual definition.

**Syntax:**
```c
data-type name(type1, type2, ..., typeN);
```

**Examples:**
```c
int sample(int, int);              // Types only (names optional)
int sample(int a, int b);          // With parameter names
float fun(int, float);             // Different types
void demo(void);                   // No return, no arguments
```

**`void demo(void);` Explanation:**
*   **`void` (first):** Function koi value return nahi karta.
*   **`void` (second):** Function koi arguments nahi leta.

### 7.1 Prototype Kab Required, Kab Optional?

| Scenario | Prototype Required? |
| :--- | :--- |
| Function definition **caller ke baad** hai | **Yes** (required) |
| Function definition **caller se pehle** hai | **Optional** (par recommended) |
| Library function (e.g., `printf`) | **Yes** (in header file, `#include <stdio.h>`) |

**Program 11.3 (PDF):** Function definition precedes `main()`, prototype optional.

```c
#include <stdio.h>

char lower_to_upper(char ch)  // Definition precedes main()
{
    char c;
    c = (ch >= 'a' && ch <= 'z') ? ('A' + ch - 'a') : ch;
    return c;
}

int main()
{
    char lower, upper;
    // char lower_to_upper(char lower);  // Prototype optional here
    printf("Please enter a lowercase character: ");
    scanf("%c", &lower);
    upper = lower_to_upper(lower);
    printf("\nThe uppercase equivalent of %c is %c\n", lower, upper);
    return 0;
}
```

### 7.2 Library Functions ka Prototype

**Where are prototypes for `printf`, `scanf`, etc.?**
*   In **header files** (`stdio.h` for I/O, `math.h` for math, `string.h` for strings).
*   `#include <stdio.h>` = file mein saare external declarations include ho jate hain.

### 7.3 `extern` Keyword (Optional)

```c
int multbyfour(int);         // Valid prototype (extern optional)
extern int multbyfour(int);  // Also valid
```

**PDF Rule:** Function declarations ke liye `extern` keyword optional hai (kyunki function declaration function body ke bina definition nahi ho sakti). Par good habit hai `extern` use karna.

### 7.4 Prototype ke Fayde

| Fayda | Explanation |
| :--- | :--- |
| **Type Checking** | Compiler correct number/type of arguments check karta hai. |
| **Correct Code Generation** | Compiler correct calling code generate karta hai. |
| **Error Detection** | Wrong arguments call par error catch hota hai. |
| **Modularity** | Function ko caller se pehle define karne ki zaroorat nahi. |

---

## 🔄 8. Nested Function Calls

**Concept:** Function call ke andar dusra function call. Function A calls B, B calls C, etc.

### Program 11.1: Largest of Three Integers

```c
#include <stdio.h>

int main()
{
    int x, y, z, w;
    int max(int, int);  // Prototype
    printf("\nx= ");
    scanf("%d", &x);
    printf("\ny= ");
    scanf("%d", &y);
    printf("\nz= ");
    scanf("%d", &z);
    w = max(x, y);                      // First call
    printf("\n\nmaximum=%d\n", max(z, w)); // Second call (nested)
    return 0;
}

int max(int a, int b)
{
    int c;
    c = (a >= b) ? a : b;
    return c;
}
```

**Flow:** `main()` → `max(x,y)` → result `w` → `max(z,w)` → final maximum.

### Program 11.2: Perfect Square Check (Multi-Level Calls)

```c
#include <stdio.h>
#include <math.h>

int main()
{
    int psquare(int);
    int num;
    printf("Enter the number: ");
    scanf("%d", &num);
    if(psquare(num))  // main() calls psquare()
    {
        printf("%d is a perfect square\n", num);
    }
    else
    {
        printf("%d is not a perfect square\n", num);
    }
    return 0;
}

int psquare(int x)
{
    int positive(int);
    float sqr;
    if(positive(x))  // psquare() calls positive()
    {
        sqr = sqrt(x);
        if(sqr - (int)sqr == 0)
            return 1;
        else
            return 0;
    }
    return 0;
}

int positive(int m)
{
    if(m > 0)
        return 1;
    else
        return 0;
}
```

**Call Chain:** `main()` → `psquare()` → `positive()`
*   Multi-level function calls possible hain.
*   Har function ka apna local scope hota hai.

---

## 🧠 9. Extra Exam Topics (Recursion, Scope, Storage Classes, Call Stack)

> [!IMPORTANT]
> Ye topics PDF mein nahi hain, par exams mein pakke aate hain.

### 9.1 Recursion (PDF Exercises mein mention)

**Definition:** Recursion ek aisa process hai jisme function **khud ko call** karta hai.

**Components:**
1.  **Base Case:** Recursion rokne ki condition.
2.  **Recursive Case:** Function khud ko call karta hai with smaller input.

**Example 1: Factorial**
```c
int factorial(int n) {
    if(n == 0 || n == 1)
        return 1;              // Base case
    else
        return n * factorial(n - 1);  // Recursive case
}
// factorial(5) = 5 * 4 * 3 * 2 * 1 = 120
```

**Example 2: Fibonacci**
```c
int fibonacci(int n) {
    if(n <= 1)
        return n;              // Base case
    else
        return fibonacci(n-1) + fibonacci(n-2);  // Recursive
}
// fibonacci(6) = 0, 1, 1, 2, 3, 5, 8 → 8
```

**Example 3: GCD (PDF Exercise)**
```c
int gcd(int m, int n) {
    if(m == n)
        return m;
    else if(m > n)
        return gcd(m - n, n);
    else
        return gcd(m, n - m);
}
// gcd(48, 18) = 6
```

**Recursion vs Iteration:**

| Feature | Recursion | Iteration (Loop) |
| :--- | :--- | :--- |
| **Memory** | More (call stack) | Less |
| **Speed** | Slower | Faster |
| **Code** | Concise, elegant | Verbose |
| **Use Case** | Tree, graph, divide-and-conquer | Simple repetitions |

### 9.2 Scope of Variables

| Scope | Description | Example |
| :--- | :--- | :--- |
| **Local** | Function/block ke andar declare, sirf wahan accessible | Function ke andar `int x;` |
| **Global** | Function ke bahar declare, sab jagah accessible | File ke top par `int x;` |
| **Parameter** | Function arguments, function ke andar local | `void f(int x)` |
| **Block** | `{}` ke andar declare, sirf us block mein | `if(1) { int x = 5; }` |

**Example:**
```c
int global = 10;  // Global

void function() {
    int local = 20;  // Local
    printf("%d %d", global, local);  // Access both
}

int main() {
    // printf("%d", local);  // Error: local not accessible
    return 0;
}
```

### 9.3 Storage Classes (Exam Important)

| Storage Class | Keyword | Scope | Lifetime | Default Value |
| :--- | :--- | :--- | :--- | :--- |
| **Automatic** | `auto` | Local | Function/block | Garbage |
| **Static Local** | `static` | Local | Program | 0 |
| **External** | `extern` | Global | Program | 0 |
| **Register** | `register` | Local | Function/block | Garbage |

**`static` Local Variable:**
```c
void counter() {
    static int count = 0;  // Value persists between calls
    count++;
    printf("%d\n", count);
}
// Calling counter() 3 times: 1, 2, 3
```

**PDF Exercise:** Recursive function ke local variables ka interpretation?
*   Har recursive call ka **apna separate set of local variables** hota hai (call stack mein).
*   `static` local variables shared hote hain (one copy across all calls).

### 9.4 Function Call Stack

**Concept:** Function calls stack mein store hote hain (LIFO—Last In First Out).

**Stack Frame:** Har function call ka apna stack frame hota hai jisme:
*   Return address
*   Local variables
*   Arguments
*   Saved registers

**Example:**
```
main() calls A() calls B()
Stack (top to bottom):
| B's frame |
| A's frame |
| main's frame |
```

**Recursion mein:** Multiple stack frames (depth = recursion depth). Deep recursion = stack overflow.

### 9.5 Function Pointers (Extra)

**Definition:** Pointer jo function ko point karta hai.

```c
int add(int a, int b) { return a + b; }
int (*funcPtr)(int, int) = add;  // Function pointer
int result = funcPtr(3, 4);     // Call via pointer (7)
```

**Use:** Callbacks, dynamic function calls, arrays of functions.

### 9.6 Variable Length Arguments (`stdarg.h`)

```c
#include <stdarg.h>

int sum(int count, ...) {
    va_list args;
    va_start(args, count);
    int total = 0;
    for(int i = 0; i < count; i++)
        total += va_arg(args, int);
    va_end(args);
    return total;
}

sum(3, 10, 20, 30);  // 60
```

### 9.7 Function Types Comparison

| Type | Example | Use |
| :--- | :--- | :--- |
| **Simple Function** | `int add(int a, int b)` | Standard use |
| **Recursive** | `int fact(int n)` | Self-calling |
| **Void Function** | `void greet()` | No return |
| **Inline (C99)** | `inline int sq(int x)` | Performance (suggestion) |
| **Function Pointer** | `int (*fp)(int)` | Callbacks |
| **Variadic** | `int printf(const char*, ...)` | Variable args |

---

## 📝 10. Summary, Cheat Sheet & Q&A

### 10.1 Summary
*   **Function:** Self-contained program segment, specific task.
*   **Components:** Name, parameters (formal), body, return value.
*   **main():** Har C program mein zaroori, execution start point.
*   **Formal vs Actual Arguments:** Definition vs call.
*   **Call by Value:** Copies passed (original unchanged). Arrays exception.
*   **Return Statement:** Value return (or empty for void).
*   **Function Prototype:** Early declaration (name, return type, params). Optional if definition before caller. Required for library functions (in header files).
*   **Nested Calls:** Multi-level function calls possible.
*   **Recursion:** Function calls itself (base case + recursive case).
*   **Scope:** Local, Global, Parameter, Block.
*   **Storage Classes:** auto, static, extern, register.

### 10.2 Cheat Sheet

```c
// Function Definition
int add(int a, int b) {
    return a + b;
}

// Function Prototype
int add(int, int);
extern int add(int a, int b);

// Function Call
int result = add(3, 4);

// Call by Value
void modify(int x) { x = 10; }  // Original unchanged

// Array (Pass by Reference)
void modifyArray(int arr[]) { arr[0] = 100; }  // Original changed

// Recursion
int fact(int n) {
    if(n <= 1) return 1;
    return n * fact(n-1);
}

// Static Local
void counter() {
    static int c = 0;
    c++;
    printf("%d", c);
}

// Storage Classes
auto int a;     // Local, default
static int b;   // Local, persists
extern int c;   // Global, from other file
register int d; // Suggest CPU register
```

### 10.3 Self-Assessment Questions (PDF Answers)

1.  **The function main() is optional in a C program. (True/False)** False (mandatory).
2.  **If the function is defined elsewhere, the function prototype must be preceded by the keyword ____.** `extern`.
3.  **The arguments that appear in function definition are called ____ arguments whereas the arguments that appear when the function is called are the ____ arguments.** formal, actual.
4.  **The return data type, function name and the list of formal parameters enclosed in brackets are separated by ____.** comma (actually space/type names, but PDF answer: comma).
5.  **Function prototype is also called ____.** Function declaration.
6.  **The function prototypes are optional. (True/False)** False (required when definition after caller; good practice always).
7.  **The function prototypes of the library functions is in the corresponding ____ files.** header.
8.  **The function prototype for the function fun() called in main() below is ____.**
    ```c
    main() {
        double x, y, z;
        z = fun(x, y);
    }
    ```
    **Answer:** `double fun(double, double);`

### 10.4 Terminal Questions (Hints)

1.  **Purpose of a function prototype?**
    *   *Ans:* Compiler ko function ke name, return type, aur parameter types batata hai. Type checking, correct code generation, aur errors catch karna.
2.  **How to define a function in C?**
    *   *Ans:* `return-type name(parameters) { body }`. Example: `int add(int a, int b) { return a + b; }`.
3.  **Syntax for calling a function?**
    *   *Ans:* `function_name(arguments);`. Example: `result = add(3, 4);`.
4.  **Can a function return a value? If so, how?**
    *   *Ans:* Yes, using `return expression;`. Return type must match function's declared return type.
5.  **How are parameters passed to a function in C?**
    *   *Ans:* Call by value (copies passed). Arrays exception (passed by reference).
6.  **Difference between formal and actual parameters?**
    *   *Ans:* Formal = function definition mein (variables). Actual = function call mein (values/expressions).

### 10.5 Extra Practice Questions (Exam Special)

1.  Write a function to check if a number is prime.
2.  Write a recursive function to reverse a number.
3.  What is the difference between call by value and call by reference?
4.  Write a function to find the GCD of two numbers using recursion.
5.  What is stack overflow? How does recursion cause it?
6.  Explain the scope of a `static` local variable.
7.  What are the advantages of functions?
8.  Write a program to swap two numbers using a function. Why does call by value fail to swap?
9.  Explain the concept of function call stack.
10. What is the difference between `void` and `int` return type?

---
> **💡 Bhai ka Gyan:** Exam mein **Function Definition Syntax**, **Formal vs Actual Arguments**, **Call by Value (with array exception)**, **Function Prototype (required vs optional)**, aur **Return Statement** ke questions pakke aate hain. Recursion (Factorial, Fibonacci, GCD) ke programs bhi practice kar lena. `static` local variable aur function call stack extra practice kar lena. `void demo(void)` ka explanation aur `extern` keyword optional rule bhi yaad rakhna. All the best! 🚀

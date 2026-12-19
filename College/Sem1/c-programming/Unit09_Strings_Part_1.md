# 🔤 C Programming - Unit 9: Strings Part 1

> **Course:** BCA - Semester 1  
> **Topic:** Strings, Null Termination, Built-in String Functions, Custom Implementations, Conversions 

---

## 📑 Table of Contents
1. [Introduction & Objectives](#-1-introduction--objectives)
2. [Strings in C (Complete)](#-2-strings-in-c-complete)
3. [String Initialization Methods (Exam Important)](#-3-string-initialization-methods-exam-important)
4. [String Input & Output (Extra Exam Topic)](#-4-string-input--output-extra-exam-topic)
5. [Built-in String Handling Functions (`<string.h>`)](#-5-built-in-string-handling-functions-stringh)
6. [Custom Implementations (PDF Code)](#-6-custom-implementations-pdf-code)
7. [Character vs String (Exam Important)](#-7-character-vs-string-exam-important)
8. [Character & Number Conversions (`atoi`, `atof`, `itoa`)](#-8-character--number-conversions-atoi-atof-itoa)
9. [Extra Exam Topics (sizeof vs strlen, 2D Strings, Pointers)](#-9-extra-exam-topics-sizeof-vs-strlen-2d-strings-pointers)
10. [PDF Exercises Solutions](#-10-pdf-exercises-solutions)
11. [Summary, Cheat Sheet & Q&A](#-11-summary-cheat-sheet--qa)

---

## 📌 1. Introduction & Objectives

Pichle unit (Unit 8) mein humne Arrays padhe. Ab Unit 9 mein hum **Strings** padhenge. C mein string ek **character array** hoti hai jo **null character (`'\0'`)** se terminate hoti hai.

**Objectives:**
*   String initialization methods discuss karna.
*   String input aur output samajhna.
*   Null termination ka concept samajhna.
*   Built-in string handling functions seekhna.

---

## 🔤 2. Strings in C (Complete)

**Definition:** C mein string **characters ka array** hoti hai, jiska end **null character (`'\0'`)** se mark hota hai.

*   **Null Character:** ASCII value **0** (named `NULL` in ASCII, par null pointer se koi relation nahi).
*   **Escape Sequence:** `'\0'` se represent karte hain.
*   **String Literal:** Double quotes (`"Hello"`) mein likhte hain. Compiler automatically character array banata hai aur end mein `\0` lagata hai.

**Example:**
```c
char string[] = "Hello, world!";
```
*   Yahan compiler array ka size **auto-compute** kar leta hai: **14** (13 characters + 1 for `\0`).
*   **Note:** Ye sirf initialization ke waqt hota hai. Baaki cases mein size khud decide karna padta hai.

**Memory Representation:**
```
"H e l l o ,   w o r l d ! \0"
 0 1 2 3 4 5 6 7 8 9 10 11 12 13
```
*   Index 13 par `\0` hai.
*   `sizeof(string)` = 14, `strlen(string)` = 13.

> [!IMPORTANT]
> **C mein Built-in String Handling kam hai:** C entire arrays ko copy/compare nahi kar sakta. Isliye `<string.h>` library ki functions use karte hain. Sirf string constants (literals) built-in hain.

---

## 🛠️ 3. String Initialization Methods (Exam Important)

### 3.1 String Literal se (Auto Null)
```c
char str[] = "Hello";        // Size 6 (5 chars + '\0')
char str[10] = "Hello";      // Size 10, baaki 5 bytes '\0' se fill
```
*   *Note:* `char str[5] = "Hello";` **Galat** hai (size 5 mein 5 chars + `\0` ke liye jagah nahi, `\0` ke bina array ban jayega). At least 6 chahiye.

### 3.2 Character List se (Manual Null)
```c
char str[] = {'H', 'e', 'l', 'l', 'o', '\0'};  // Size 6
char str[6] = {'H', 'e', 'l', 'l', 'o', '\0'};
```
*   *Warning:* Agar `'\0'` nahi lagayenge, toh ye sirf character array hogi, **string nahi**. `printf("%s")` garbage print karega ya crash ho jayega.

### 3.3 Pointer se (String Literal)
```c
char *str = "Hello";  // Pointer to string literal
```
*   **Warning:** Ye **read-only** memory (string literal pool) mein hota hai. Isko modify karna (`str[0] = 'h'`) **undefined behavior** hai (crash ho sakta hai).

### 3.4 Character Array with Size (Empty)
```c
char str[20];  // Uninitialized, garbage values
char str[20] = "";  // Empty string (str[0] = '\0')
```

### 3.5 Compiler Auto-Sizing Rule
```c
char str[] = "Hello";  // Compiler size = 6
```
Ye sirf **initialization ke waqt** allowed hai. Baad mein `str = "World"` **illegal** hai (array assignment allowed nahi).

---

## ⌨️ 4. String Input & Output (Extra Exam Topic)

> [!IMPORTANT]
> PDF mein Input/Output detail mein nahi hai, par exams mein pakka aata hai.

### 4.1 Output Functions

| Function | Description | Example |
| :--- | :--- | :--- |
| **`printf("%s", str)`** | Formatted string print. | `printf("%s\n", str);` |
| **`puts(str)`** | String print + automatically newline `\n`. | `puts(str);` |

> **Note:** `printf` ko hamesha **string** chahiye (first argument). `printf('\n')` **galat** hai. `printf("\n")` **sahi** hai. `putchar('\n')` **sahi** hai (single char ke liye).

### 4.2 Input Functions

| Function | Description | Issue |
| :--- | :--- | :--- |
| **`scanf("%s", str)`** | String read karta hai, par **space par ruk jata hai**. | "Hello World" mein sirf "Hello" read karega. |
| **`gets(str)`** | Poori line (spaces ke saath) read karta hai. | **Unsafe** (buffer overflow, no bounds check). Deprecated. |
| **`fgets(str, size, stdin)`** | Safe function, max `size-1` characters read karta hai, spaces ke saath. | **Recommended** (safe). |
| **`scanf("%[^\n]s", str)`** | Newline tak read karta hai (spaces ke saath). | Advanced trick, safe nahi. |

**Example:**
```c
char str[100];
scanf("%s", str);          // Sirf ek word
gets(str);                 // Poori line (unsafe)
fgets(str, 100, stdin);    // Safe, max 99 chars
```

---

## 📚 5. Built-in String Handling Functions (`<string.h>`)

Header file: `#include <string.h>`

### 5.1 `strlen()` - Length
*   String ki length return karta hai, **`\0` ko count nahi karta**.
*   **Syntax:** `size_t strlen(const char *str);`

```c
char str[] = "abc";
int len = strlen(str);
printf("%d\n", len);  // Output: 3
```

### 5.2 `strcpy()` - Copy
*   Ek string ko dusre mein copy karta hai (destination first argument).
*   **Syntax:** `char *strcpy(char *dest, const char *src);`

```c
#include <string.h>
char string1[] = "Hello, world!";
char string2[20];
strcpy(string2, string1);  // string2 = "Hello, world!"
```
*   **Warning:** Destination array **big enough** hona chahiye, warna buffer overflow.

### 5.3 `strcmp()` - Compare
*   Do strings compare karta hai.
*   **Return:**
    *   `0` → Strings equal
    *   Negative → First string alphabetically "less than" second
    *   Positive → First string "greater than" second

```c
char string3[] = "this is";
char string4[] = "a test";
if(strcmp(string3, string4) == 0)
    printf("strings are equal\n");
else
    printf("strings are different\n");
// Output: strings are different
```

> [!WARNING]
> **`strcmp` Boolean nahi return karta!** 
> `if(strcmp(a, b))` → **Unequal** hone par true (kyunki unequal = non-zero). 
> `if(!strcmp(a, b))` → **Equal** hone par true. 
> Confusing hai, isliye `== 0` ya `!= 0` use karo.

### 5.4 `strcat()` - Concatenate
*   Ek string ko dusri string ke end mein append karta hai (destination mein hi change).
*   **Syntax:** `char *strcat(char *dest, const char *src);`

```c
char string5[20] = "Hello, ";
char string6[] = "world!";
strcat(string5, string6);  // string5 = "Hello, world!"
```
*   **Warning:** Destination array mein extra space honi chahiye appended characters ke liye.

---

## 🛠️ 6. Custom Implementations (PDF Code)

PDF mein diye gaye custom implementations (`mystrcpy`, `mystrcmp`, `mystrlen`, `substr`) exam mein bahut important hain.

### 6.1 `mystrcpy` - 3 Ways (PDF)

**Way 1: While Loop**
```c
mystrcpy(char dest[], char src[]) {
    int i = 0;
    while(src[i] != '\0') {
        dest[i] = src[i];
        i++;
    }
    dest[i] = '\0';
}
```

**Way 2: For Loop**
```c
for(i = 0; src[i] != '\0'; i++)
    dest[i] = src[i];
dest[i] = '\0';
```

**Way 3: Explicit If-Break**
```c
for(i = 0; ; i++) {
    dest[i] = src[i];
    if(src[i] == '\0')
        break;
}
```

**Way 4 (Advanced): Combined Assignment + Test**
```c
while((dest[i] = src[i]) != '\0')
    i++;
```

### 6.2 `mystrcmp` - Compare (PDF)
```c
mystrcmp(char str1[], char str2[]) {
    int i = 0;
    while(1) {
        if(str1[i] != str2[i])
            return str1[i] - str2[i];
        if(str1[i] == '\0' || str2[i] == '\0')
            return 0;
        i++;
    }
}
```
**Logic:**
*   Characters ek-ek karke compare karo.
*   Agar differ hain, toh `str1[i] - str2[i]` return karo (negative/positive).
*   Agar dono `\0` hain, toh strings equal → return 0.
*   Loop `while(1)` infinite lagta hai, par `return` se exit ho jata hai.

**Note:** Upper vs lowercase comparison ASCII values par based hai (e.g., 'A'=65, 'a'=97). Isliye 'a' > 'A'.

### 6.3 `mystrlen` - Length (PDF)
```c
int mystrlen(char str[]) {
    int i;
    for(i = 0; str[i] != '\0'; i++)
        {}
    return i;
}
```
*   Loop body empty hai kyunki saara kaam `for` header mein ho jata hai.
*   Semikolon version: `for(i = 0; str[i] != '\0'; i++);`

### 6.4 `substr` - Substring Extraction (PDF)
```c
substr(char dest[], char src[], int offset, int len) {
    int i;
    for(i = 0; i < len && src[offset + i] != '\0'; i++)
        dest[i] = src[i + offset];
    dest[i] = '\0';
}
```
**Example:**
```c
char string8[] = "this is a test";
char string9[10];
substr(string9, string8, 5, 4);  // offset=5, len=4
printf("%s\n", string9);  // Output: "is a"
```
*   `src[5]` se 4 characters (`"is a"`) extract hote hain.
*   Loop tab bhi ruk jata hai jab `len` characters copy ho jayein ya `src` khatam ho jaye.

---

## ⚔️ 7. Character vs String (Exam Important)

| Aspect | Character | String |
| :--- | :--- | :--- |
| **Quotes** | Single quotes `'A'` | Double quotes `"A"` |
| **Size** | 1 byte | 2 bytes (1 char + `\0`) |
| **Representation** | Integer (ASCII value) | Array of characters |
| **Example** | `char c = 'H';` | `char s[] = "H";` |
| **Modify** | `c = 'h';` | `s[0] = 'h';` (array element) |

**PDF ke Important Points:**
*   `'A'` aur `"A"` **same nahi hain**. `'A'` ek char hai (1 byte), `"A"` ek string hai (2 bytes: 'A' + '\0').
*   `string[0] = 'H';` → **Sahi** (character constant).
*   `string[0] = "H";` → **Galat** (string constant assign nahi kar sakte char mein).
*   `printf("\n");` → **Sahi** (printf string chahta hai).
*   `printf('\n');` → **Galat** (char pass kar rahe hain).
*   `putchar('\n');` → **Sahi** (putchar char chahta hai).
*   `putchar("\n");` → **Galat** (string pass kar rahe hain).

---

## 🔢 8. Character & Number Conversions (`atoi`, `atof`, `itoa`)

### 8.1 ASCII Representation
C mein har character internally ek **small integer (ASCII value)** hota hai.
*   `'A'` = 65, `'a'` = 97, `'+'` = 43, `'0'` = 48, `'1'` = 49.

**Warning:** `int i = '1';` → `i` mein **49** aayega, **1 nahi**.

### 8.2 Digit Character Arithmetic (PDF)
Digit characters contiguous hote hain (0-9 ke ASCII values ek ke baad ek).
*   `'1' - '0'` = 1
*   `c - '0'` → digit character `c` ki numeric value.
*   `i + '0'` → integer `i` (0-9) ka digit character.

**Example:**
```c
char c = '7';
int val = c - '0';   // val = 7
char ch = 5 + '0';   // ch = '5'
```

### 8.3 String to Integer: `atoi()`
*   **Header:** `<stdlib.h>`
*   **Purpose:** ASCII to Integer. String of digits ko integer mein convert karta hai.

```c
char string[] = "123";
int i = atoi(string);    // i = 123
int j = atoi("456");     // j = 456
```

### 8.4 String to Float: `atof()`
*   **Header:** `<stdlib.h>`
*   **Purpose:** ASCII to Float. String ko floating-point number mein convert karta hai.

```c
char str[] = "3.14";
float num = atof(str);
printf("The floating-point number is: %f\n", num);
// Output: The floating-point number is: 3.140000
```

### 8.5 Integer to String: `itoa()`
*   **Header:** `<stdlib.h>` (non-standard, Windows/Turbo C)
*   **Purpose:** Integer to ASCII (string). 3 arguments: integer, char array, base.

```c
int num = 123;
char str[10];
itoa(num, str, 10);  // base 10 (decimal)
printf("The string representation is: %s\n", str);
// Output: The string representation is: 123
```

> [!NOTE]
> **Standard C mein `itoa()` nahi hai.** Standard alternative: `sprintf(str, "%d", num);` use karo. Exam mein `itoa` ka concept pucha jata hai.

---

## 📊 9. Extra Exam Topics (sizeof vs strlen, 2D Strings, Pointers)

> [!IMPORTANT]
> Ye topics PDF mein nahi hain, par exams mein pakke aate hain.

### 9.1 `sizeof` vs `strlen`

| Feature | `sizeof` | `strlen` |
| :--- | :--- | :--- |
| **Type** | Operator (compile-time) | Function (`<string.h>`) |
| **Returns** | Total bytes (array size including `\0`) | Number of characters (excluding `\0`) |
| **Works on** | Any data type | Only strings (char arrays) |
| **Example** | `sizeof("Hello")` = 6 | `strlen("Hello")` = 5 |

```c
char str[] = "Hello";
printf("%zu\n", sizeof(str));  // 6
printf("%zu\n", strlen(str));  // 5
```

### 9.2 Array of Strings (2D Char Array)
Multiple strings store karne ke liye 2D char array use karte hain.

```c
char names[3][20] = {"Alice", "Bob", "Charlie"};
printf("%s", names[0]);  // Alice
printf("%s", names[1]);  // Bob
```

**Alternative:** Pointer array (more flexible, but string literals read-only):
```c
char *names[] = {"Alice", "Bob", "Charlie"};
```

### 9.3 Pointers to Strings (Exam Important)

**Array vs Pointer:**
```c
char str1[] = "Hello";   // Modifiable array (stack/data segment)
char *str2 = "Hello";    // Pointer to string literal (read-only)
```

| Feature | `char str[]` | `char *str` |
| :--- | :--- | :--- |
| **Modifiable?** | Yes | No (read-only literal) |
| **Memory** | Array (stack/data) | Pointer (stack) + Literal (read-only) |
| **`sizeof`** | Array size | Pointer size (4/8 bytes) |
| **Assignment** | `str = "World"` illegal | `str = "World"` legal |

### 9.4 Safe String Functions

| Unsafe Function | Safe Alternative | Why? |
| :--- | :--- | :--- |
| `strcpy(dest, src)` | `strncpy(dest, src, n)` | Max `n` chars copy, prevents overflow. |
| `strcat(dest, src)` | `strncat(dest, src, n)` | Max `n` chars append. |
| `strcmp(a, b)` | `strncmp(a, b, n)` | Compare first `n` chars. |
| `gets(str)` | `fgets(str, size, stdin)` | Max `size-1` chars, safe. |

### 9.5 More `<string.h>` Functions (PDF Summary mein mention)
*   **`strchr(str, ch)`:** First occurrence of character `ch` find karta hai (pointer return).
*   **`strrchr(str, ch)`:** Last occurrence find karta hai.
*   **`strstr(str1, str2)`:** Substring `str2` ko `str1` mein dhundhta hai.
*   **`strtok(str, delimiters)`:** String ko tokens mein split karta hai (delimiters ke basis par).
*   **`strrev(str)`:** String reverse karta hai (non-standard, `<string.h>` mein nahi).
*   **`strlwr(str)` / `strupr(str)`:** Lowercase/uppercase convert karta hai (non-standard).

---

## 🏋️ 10. PDF Exercises Solutions

### Exercise 1: Count Vowels and Consonants
```c
#include <stdio.h>
#include <ctype.h>

int main() {
    char str[100];
    int i = 0, vowels = 0, consonants = 0;

    printf("Enter a string: ");
    fgets(str, 100, stdin);

    while(str[i] != '\0') {
        char ch = tolower(str[i]);
        if(ch == 'a' || ch == 'e' || ch == 'i' || ch == 'o' || ch == 'u')
            vowels++;
        else if(ch >= 'a' && ch <= 'z')
            consonants++;
        i++;
    }
    printf("Vowels: %d\nConsonants: %d\n", vowels, consonants);
    return 0;
}
```

### Exercise 2: Reverse a String
```c
#include <stdio.h>
#include <string.h>

int main() {
    char str[100], rev[100];
    int len, i;

    printf("Enter a string: ");
    fgets(str, 100, stdin);
    str[strcspn(str, "\n")] = '\0'; // Remove newline

    len = strlen(str);
    for(i = 0; i < len; i++)
        rev[i] = str[len - 1 - i];
    rev[len] = '\0';

    printf("Reversed: %s\n", rev);
    return 0;
}
```

### Exercise 3: Palindrome Check
```c
#include <stdio.h>
#include <string.h>

int main() {
    char str[100];
    int i, len, isPalin = 1;

    printf("Enter a string: ");
    fgets(str, 100, stdin);
    str[strcspn(str, "\n")] = '\0';

    len = strlen(str);
    for(i = 0; i < len / 2; i++) {
        if(str[i] != str[len - 1 - i]) {
            isPalin = 0;
            break;
        }
    }
    if(isPalin)
        printf("Palindrome\n");
    else
        printf("Not Palindrome\n");
    return 0;
}
```

### Exercise 4: Find Length (Without `strlen`)
```c
#include <stdio.h>

int main() {
    char str[100];
    int len = 0;

    printf("Enter a string: ");
    fgets(str, 100, stdin);
    str[strcspn(str, "\n")] = '\0';

    while(str[len] != '\0')
        len++;

    printf("Length: %d\n", len);
    return 0;
}
```

---

## 📝 11. Summary, Cheat Sheet & Q&A

### 11.1 Summary
*   **String:** Character array terminated by `\0` (ASCII 0).
*   **Initialization:** String literal (auto `\0`), char list (manual `\0`), pointer (read-only literal).
*   **Functions:** `strlen` (length), `strcpy` (copy), `strcmp` (compare), `strcat` (concatenate).
*   **Custom Implementations:** `mystrcpy` (3 ways), `mystrcmp`, `mystrlen`, `substr`.
*   **Char vs String:** `'A'` (1 byte) ≠ `"A"` (2 bytes).
*   **Conversions:** `atoi` (string → int), `atof` (string → float), `itoa` (int → string).
*   **ASCII Arithmetic:** `c - '0'` (digit value), `i + '0'` (digit char).
*   **Safe Functions:** `fgets`, `strncpy`, `strncat`, `strncmp`.

### 11.2 Cheat Sheet

```c
// Declaration & Initialization
char str[] = "Hello";            // Auto '\0'
char str[20] = "Hello";          // Size 20
char str[] = {'H','e','l','l','o','\0'};
char *str = "Hello";             // Read-only

// Input/Output
scanf("%s", str);                // Word only
fgets(str, 100, stdin);          // Full line (safe)
printf("%s", str);
puts(str);                       // + newline

// Built-in Functions
strlen(str);
strcpy(dest, src);
strcmp(s1, s2);                  // 0 = equal
strcat(dest, src);

// Conversions
int n = atoi("123");
float f = atof("3.14");
itoa(123, str, 10);

// ASCII Arithmetic
int digit = c - '0';
char ch = n + '0';
```

### 11.3 Self-Assessment Questions (PDF Answers)
1.  **Will there be a compilation error for `char str1[10]; str1="Hello, world";`?** **Yes** (array assignment illegal).
2.  **Library function used to copy one string to another?** `strcpy`.
3.  **`atoi` can be used for any string. (True/False)** **False** (only numeric strings; non-numeric returns 0).
4.  **Function to find length?** (a) `strlen()`.
5.  **`strcmp()` returns what if strings equal?** (a) `0`.
6.  **Function compares two strings?** (b) `strcmp()` *(PDF answer key says "strcompare" which is a typo; correct is `strcmp`)*.

### 11.4 Terminal Questions (Hints)
1.  **Define null-terminated string and significance.** (Refer Section 2)
2.  **Purpose of `\0`?** Marks end of string; functions like `strlen`, `strcpy`, `strcmp` rely on it.
3.  **Difference between null-terminated string and character array.** (String = char array + `\0`; char array may not have `\0`.)
4.  **How length determined?** Count characters until `\0` (using `strlen` or loop).
5.  **Importance of null-terminated in `strlen`, `strcpy`, `strcmp`?** Ye functions `\0` tak hi operate karte hain; `\0` ke bina behavior undefined.

### 11.5 Extra Practice Questions (Exam Special)
1.  Write a program to concatenate two strings without using `strcat`.
2.  Write a program to compare two strings without using `strcmp`.
3.  What is the output of `printf("%d", 'A' - 'a');`? (-32 in ASCII)
4.  Differentiate between `scanf("%s")` and `gets()`.
5.  Explain `sizeof("Hello")` vs `strlen("Hello")`.
6.  Convert string `"123"` to integer and integer `456` to string.

---
> **💡 Bhai ka Gyan:** Exam mein **String Initialization (char list vs literal)**, **`strlen`, `strcpy`, `strcmp`, `strcat` (working + custom code)**, **Char vs String**, aur **`atoi`/`atof`/`itoa`** ke questions pakke aate hain. `mystrcpy` ki 3 ways aur `substr` ka code bhi practice kar lena. `sizeof` vs `strlen` ka difference aur `fgets` ki safety bhi yaad rakhna. All the best! 🚀

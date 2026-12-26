# 🔤 C Programming - Unit 10: String Part 2

> **Course:** BCA - Semester 1  
> **Topic:** String Searching & Extraction, Case Conversion, Modification, Formatting, Manipulation Programs

---

## 📑 Table of Contents
1. [Introduction & Objectives](#-1-introduction--objectives)
2. [Operations on Strings - Overview](#-2-operations-on-strings---overview)
3. [String Searching & Extraction](#-3-string-searching--extraction)
4. [String Case Conversion](#-4-string-case-conversion)
5. [String Modification](#-5-string-modification)
6. [String Formatting (`sprintf`, `snprintf`, `scanf`, `sscanf`)](#-6-string-formatting-sprintf-snprintf-scanf-sscanf)
7. [String Manipulation Programs (PDF Codes)](#-7-string-manipulation-programs-pdf-codes)
8. [Extra Exam Topics (More `string.h` Functions, Security, Custom Code)](#-8-extra-exam-topics-more-stringh-functions-security-custom-code)
9. [Common Errors & Best Practices](#-9-common-errors--best-practices)
10. [Summary, Cheat Sheet & Q&A](#-10-summary-cheat-sheet--qa)

---

## 📌 1. Introduction & Objectives

Unit 9 (Strings Part 1) mein humne basic string concepts (null termination, `strlen`, `strcpy`, `strcmp`, `strcat`) seekhe. Ab Unit 10 mein **advanced string operations** hain:
*   **String Searching & Extraction:** Substring dhundhna, character find karna, tokenize karna, substring extract karna.
*   **Case Conversion:** Uppercase/lowercase mein convert karna.
*   **String Modification:** Character replace, whitespace remove, content insert.
*   **String Formatting:** `sprintf`, `snprintf`, `scanf`, `sscanf`.

**Objectives:**
*   Fundamental string manipulation techniques samajhna.
*   Case conversion functions (`toupper`, `tolower`) seekhna.
*   String modification operations enhance karna.
*   Formatting functions (`sprintf`, `snprintf`, `scanf`, `sscanf`) utilize karna.

---

## 🗂️ 2. Operations on Strings - Overview

PDF ke according string operations ke main categories:

| Operation | Functions Used |
| :--- | :--- |
| **Initialization** | Character arrays, string literals |
| **Input/Output** | `scanf`, `printf`, `gets`, `puts`, `fgets` |
| **Concatenation** | `strcat()` |
| **Length Calculation** | `strlen()` |
| **String Copying** | `strcpy()`, `strncpy()` |
| **Comparison** | `strcmp()` |
| **Searching & Extraction** | `strstr()`, `strchr()`, `strtok()` |
| **Modification** | Character replacement, whitespace removal, insertion |
| **Case Conversion** | `toupper()`, `tolower()` |
| **String Formatting** | `sprintf()`, `snprintf()`, `scanf()`, `sscanf()` |

---

## 🔍 3. String Searching & Extraction

**Definition:** String searching aur extraction wo process hai jisme hum ek string mein **specific patterns ya substrings** dhundhte hain aur relevant information extract karte hain.

**Operations:**
1.  Substring search karna.
2.  Individual character find karna.
3.  String ko tokens mein break karna.
4.  Position aur length ke basis par substring extract karna.

### 3.1 Finding a Substring: `strstr()`

**Purpose:** Ek string mein substring ki **first occurrence** dhundhta hai.

**Syntax:** `char *strstr(const char *haystack, const char *needle);`

*   **Returns:** Pointer to first occurrence, ya `NULL` agar not found.

**PDF Code:**
```c
#include <stdio.h>
#include <string.h>

int main() {
    char str[] = "hello world";
    char *substr = strstr(str, "world");

    if (substr != NULL) {
        printf("Substring found at index: %ld\n", substr - str);
    } else {
        printf("Substring not found\n");
    }
    return 0;
}
```
**Output:** `Substring found at index: 6`

*   **Explanation:** `substr - str` pointer difference se index milta hai (6). "world" index 6 se shuru hota hai ("hello " = 6 chars).

### 3.2 Finding Characters: `strchr()` and `strrchr()`

**`strchr()`:** First occurrence of character.
**Syntax:** `char *strchr(const char *str, int ch);`

**PDF Code:**
```c
#include <stdio.h>
#include <string.h>

int main() {
    char str[] = "hello world";
    char *ch = strchr(str, 'o');

    if (ch != NULL) {
        printf("Character found at index: %ld\n", ch - str);
    } else {
        printf("Character not found\n");
    }
    return 0;
}
```
**Output:** `Character found at index: 4`

**`strrchr()` (Extra Exam Topic):** Last occurrence of character.
```c
char *ch = strrchr(str, 'o'); // Last 'o' (index 7)
```

> [!NOTE]
> **Difference:** `strchr` = first occurrence, `strrchr` = last occurrence. `strstr` = substring, `strchr` = single character.

### 3.3 Tokenizing a String: `strtok()`

**Purpose:** String ko delimiters ke basis par smaller tokens mein break karta hai.

**Syntax:** `char *strtok(char *str, const char *delimiters);`

*   **First Call:** `strtok(str, delimiter)` → first token return.
*   **Subsequent Calls:** `strtok(NULL, delimiter)` → next tokens.
*   **Note:** Original string modify ho jati hai (tokens ke end par `\0` lagata hai).

**PDF Code:**
```c
#include <stdio.h>
#include <string.h>

int main() {
    char str[] = "apple,banana,orange";
    char *token = strtok(str, ",");

    while (token != NULL) {
        printf("%s\n", token);
        token = strtok(NULL, ",");
    }
    return 0;
}
```
**Output:**
```
apple
banana
orange
```

*   **Explanation:** `strtok(str, ",")` first token "apple" deta hai. Phir `strtok(NULL, ",")` next tokens deta hai.
*   **Warning:** Original string `str` modify ho jati hai (commas `\0` se replace ho jate hain).

### 3.4 Extracting Substrings: `strncpy()`

**Purpose:** Position aur length ke basis par substring extract karna.

**Syntax:** `char *strncpy(char *dest, const char *src, size_t n);`

**PDF Code:**
```c
#include <stdio.h>
#include <string.h>

int main() {
    char str[] = "hello world";
    char substr[6];

    strncpy(substr, str + 6, 5);  // Start at index 6, copy 5 chars
    substr[5] = '\0';             // Null terminate manually

    printf("Substring: %s\n", substr);
    return 0;
}
```
**Output:** `Substring: world`

*   **Explanation:** `str + 6` = pointer to "world". `strncpy` 5 chars copy karta hai ("world"). `substr[5] = '\0'` null terminate karta hai (kyunki `strncpy` automatically null terminate nahi karta agar source length >= n ho).
*   **Warning:** `strncpy` automatically `\0` nahi lagata. Manually lagana zaroori hai.

> [!IMPORTANT]
> **`strncpy` ka Pitfall:** Agar source string `n` characters se chhoti hai, toh `strncpy` baaki bache bytes ko `\0` se fill karta hai. Agar source >= `n` hai, toh `\0` **nahi** lagata — manually lagana padta hai.

---

## 🔠 4. String Case Conversion

**Purpose:** String ke characters ka case change karna (uppercase ↔ lowercase).

**Functions (from `<ctype.h>`):**
*   **`toupper(ch)`:** Character ko uppercase mein convert karta hai.
*   **`tolower(ch)`:** Character ko lowercase mein convert karta hai.

*Note:* Ye functions **single character** par kaam karte hain. Poori string ke liye loop chahiye.

**PDF Code:**
```c
#include <stdio.h>
#include <ctype.h>
#include <string.h>

int main() {
    char str[] = "Hello World";

    // Convert all characters to uppercase
    for (int i = 0; i < strlen(str); i++) {
        str[i] = toupper(str[i]);
    }
    printf("Uppercase string: %s\n", str);

    // Convert all characters to lowercase
    for (int i = 0; i < strlen(str); i++) {
        str[i] = tolower(str[i]);
    }
    printf("Lowercase string: %s\n", str);

    return 0;
}
```
**Output:**
```
Uppercase string: HELLO WORLD
Lowercase string: hello world
```

*   **Explanation:** Loop har character par `toupper`/`tolower` apply karta hai.
*   **Note:** `toupper`/`tolower` non-alphabetic characters (digits, punctuation) ko unchanged chhod dete hain.

> [!TIP]
> **Exam Important:** `toupper`/`tolower` `<ctype.h>` mein hain, `<string.h>` mein nahi. Non-alphabetic chars par koi effect nahi hota.

---

## ✏️ 5. String Modification

**Definition:** String ka content alter karna — characters replace, whitespace remove, content insert, etc.

**PDF Code:**
```c
#include <stdio.h>
#include <string.h>

int main() {
    char str[] = "Hello, World!";

    // Replace a character
    str[7] = 'P';  // Replace 'W' with 'P'

    // Remove whitespace
    int src = 0, dst = 0;
    while (str[src]) {
        if (str[src] != ' ') {
            str[dst++] = str[src];
        }
        src++;
    }
    str[dst] = '\0';  // Null-terminate the modified string

    // Insert additional content
    strcat(str, "Welcome");

    printf("Modified string: %s\n", str);
    return 0;
}
```
**Output:** `Modified string: Hello,Porld!Welcome`

**Breakdown:**
1.  **Replace:** `str[7] = 'P'` → "Hello, World!" → "Hello, Porld!"
2.  **Remove Whitespace:** Two-pointer approach. `src` scans, `dst` writes non-space chars. Result: "Hello,Porld!"
3.  **Insert:** `strcat(str, "Welcome")` → "Hello,Porld!Welcome"

> [!WARNING]
> **Whitespace Check:** PDF mein `str[src] != ''` likha hai (empty char), par sahi hai `str[src] != ' '` (space). Empty char literal invalid hai.

---

## 📝 6. String Formatting (`sprintf`, `snprintf`, `scanf`, `sscanf`)

### 6.1 `sprintf()` — Format to String

**Purpose:** `printf()` jaisa, par output string mein store karta hai (stdout par nahi).

**Syntax:** `int sprintf(char *str, const char *format, ...);`

```c
char str[100];
int num1 = 10, num2 = 20;
sprintf(str, "Sum of %d and %d is %d", num1, num2, num1 + num2);
// str = "Sum of 10 and 20 is 30"
```

**Danger:** Buffer overflow risk — koi size check nahi.

### 6.2 `snprintf()` — Safe Format to String

**Purpose:** `sprintf()` jaisa, par **maximum characters limit** ke saath.

**Syntax:** `int snprintf(char *str, size_t size, const char *format, ...);`

*   Max `size-1` characters write karta hai, phir `\0` lagata hai.
*   Return: Number of characters that **would have been written** (excluding `\0`).

```c
char str[100];
snprintf(str, sizeof(str), "Sum of %d and %d is %d", num1, num2, num1 + num2);
// Safe: max 99 chars write honge
```

**Comparison:**

| Feature | `sprintf()` | `snprintf()` |
| :--- | :--- | :--- |
| **Size Limit** | No | Yes (`size` parameter) |
| **Buffer Overflow** | Risk | Safe |
| **Return** | Chars written | Chars that would be written |
| **Use Case** | Trusted data | User input, security-critical |

### 6.3 `scanf()` — Formatted Input from stdin

**Purpose:** Standard input (keyboard) se formatted data read karta hai.

```c
int input;
printf("Enter a number: ");
scanf("%d", &input);
```

### 6.4 `sscanf()` — Formatted Input from String

**Purpose:** `scanf()` jaisa, par input string se read karta hai (stdin se nahi).

**Syntax:** `int sscanf(const char *str, const char *format, ...);`

**PDF Code:**
```c
char data[] = "Name: John Age: 25";
char name[20];
int age;
sscanf(data, "Name: %s Age: %d", name, &age);
printf("Name: %s, Age: %d\n", name, age);
```
**Output:** `Name: John, Age: 25`

*   **Explanation:** `sscanf` string `data` ko parse karta hai. "Name: " aur " Age: " literals match hote hain, `%s` → name, `%d` → age.
*   **Return:** Number of successfully assigned items (2 in this case). Failed assignment → less than expected.

**Comparison:**

| Feature | `scanf()` | `sscanf()` |
| :--- | :--- | :--- |
| **Input Source** | stdin (keyboard) | String |
| **Use Case** | User input | Parse existing string data |
| **Return** | Items assigned | Items assigned |

> [!IMPORTANT]
> **Exam Important:** `sprintf`/`snprintf` = **output to string** (formatting). `scanf`/`sscanf` = **input from string** (parsing). `snprintf` is safer than `sprintf`.

---

## 💻 7. String Manipulation Programs (PDF Codes)

PDF mein diye gaye saare programs:

### 7.1 String Length: `strlen()`
```c
#include <stdio.h>
#include <string.h>

int main() {
    char str[] = "Hello, World!";
    int length = strlen(str);
    printf("Length of the string: %d\n", length);
    return 0;
}
// Output: Length of the string: 13
```

### 7.2 String Concatenation: `strcat()`
```c
#include <stdio.h>
#include <string.h>

int main() {
    char str1[20] = "Hello";
    char str2[] = ", World!";
    strcat(str1, str2);
    printf("Concatenated string: %s\n", str1);
    return 0;
}
// Output: Concatenated string: Hello, World!
```

### 7.3 String Copy: `strcpy()`
```c
#include <stdio.h>
#include <string.h>

int main() {
    char src[] = "Hello, World!";
    char dest[20];
    strcpy(dest, src);
    printf("Copied string: %s\n", dest);
    return 0;
}
// Output: Copied string: Hello, World!
```

### 7.4 String Comparison: `strcmp()`
```c
#include <stdio.h>
#include <string.h>

int main() {
    char str1[] = "hello";
    char str2[] = "world";
    int result = strcmp(str1, str2);
    if (result == 0) {
        printf("Strings are equal\n");
    } else {
        printf("Strings are not equal\n");
    }
    return 0;
}
// Output: Strings are not equal
```

### 7.5 String Reversal (Manual)
```c
#include <stdio.h>
#include <string.h>

int main() {
    char str[] = "Hello, World!";
    int length = strlen(str);
    for (int i = length - 1; i >= 0; i--) {
        printf("%c", str[i]);
    }
    printf("\n");
    return 0;
}
// Output: !dlroW ,olleH
```

### 7.6 Substring Extraction: `strncpy()`
```c
#include <stdio.h>
#include <string.h>

int main() {
    char str[] = "Hello, World!";
    char sub[20];
    strncpy(sub, str + 7, 5);
    sub[5] = '\0';
    printf("Substring: %s\n", sub);
    return 0;
}
// Output: Substring: World
```

### 7.7 Finding Substring: `strstr()`
```c
#include <stdio.h>
#include <string.h>

int main() {
    char str[] = "Hello, World!";
    char *substr = strstr(str, "World");
    if (substr != NULL) {
        printf("Substring found at index: %ld\n", substr - str);
    } else {
        printf("Substring not found\n");
    }
    return 0;
}
// Output: Substring found at index: 7
```

### 7.8 Case Conversion: `toupper()`
```c
#include <stdio.h>
#include <ctype.h>

int main() {
    char str[] = "Hello, World!";
    for (int i = 0; str[i] != '\0'; i++) {
        str[i] = toupper(str[i]);
    }
    printf("Uppercase string: %s\n", str);
    return 0;
}
// Output: Uppercase string: HELLO, WORLD!
```

---

## 📚 8. Extra Exam Topics (More `string.h` Functions, Security, Custom Code)

> [!IMPORTANT]
> Ye topics PDF mein nahi hain, par exams mein pakke aate hain.

### 8.1 More `<string.h>` Functions

| Function | Purpose | Example |
| :--- | :--- | :--- |
| **`strrchr(str, ch)`** | Last occurrence of character | `strrchr("hello", 'l')` → last 'l' |
| **`strspn(str, accept)`** | Length of initial segment containing only accept chars | `strspn("abc123", "abc")` → 3 |
| **`strcspn(str, reject)`** | Length of initial segment NOT containing reject chars | `strcspn("abc123", "123")` → 3 |
| **`strpbrk(str, accept)`** | First occurrence of any char from accept | `strpbrk("hello", "aeiou")` → 'e' |
| **`strsep(&str, delim)`** | Like `strtok`, but handles empty tokens | `strsep` for consecutive delimiters |
| **`memcpy(dest, src, n)`** | Copy n bytes (any data type) | Binary data copy |
| **`memmove(dest, src, n)`** | Copy n bytes (overlap safe) | Overlapping regions |
| **`memset(dest, ch, n)`** | Fill n bytes with ch | `memset(str, 0, 100)` |
| **`memcmp(s1, s2, n)`** | Compare n bytes | Binary comparison |

### 8.2 `strtok()` vs `strsep()`
*   **`strtok`:** Consecutive delimiters skip karta hai (empty tokens ignore).
*   **`strsep`:** Empty tokens preserve karta hai (thread-safe nahi, par better).
*   **Thread-safety:** `strtok` reentrant nahi hai (global state). `strtok_r` (POSIX) reentrant version hai.

### 8.3 Format String Vulnerability (Security)

**Problem:** `printf(userInput)` ya `sprintf(buffer, userInput)` — agar user `%n` ya `%s` inject kare, toh crash ya info leak.

**Safe:** `printf("%s", userInput)` ya `sprintf(buffer, "%s", userInput)`.

### 8.4 Custom Implementations (Exam Important)

**`mystrlen`:**
```c
int mystrlen(char str[]) {
    int i;
    for(i = 0; str[i] != '\0'; i++) {}
    return i;
}
```

**`mystrcat`:**
```c
void mystrcat(char dest[], char src[]) {
    int i = 0, j = 0;
    while(dest[i] != '\0') i++;
    while(src[j] != '\0') {
        dest[i] = src[j];
        i++; j++;
    }
    dest[i] = '\0';
}
```

**`mystrrev`:**
```c
void mystrrev(char str[]) {
    int len = mystrlen(str);
    for(int i = 0; i < len/2; i++) {
        char temp = str[i];
        str[i] = str[len-1-i];
        str[len-1-i] = temp;
    }
}
```

**`mystrstr`:**
```c
char *mystrstr(char str[], char sub[]) {
    int i, j;
    for(i = 0; str[i] != '\0'; i++) {
        for(j = 0; sub[j] != '\0' && str[i+j] == sub[j]; j++);
        if(sub[j] == '\0') return &str[i];
    }
    return NULL;
}
```

### 8.5 Array of Strings (2D Char Array)

```c
char names[3][20] = {"Alice", "Bob", "Charlie"};
printf("%s", names[0]);  // Alice
```

**Pointer Array:**
```c
char *names[] = {"Alice", "Bob", "Charlie"};
```

### 8.6 Command-Line Arguments (`argc`, `argv`)

```c
int main(int argc, char *argv[]) {
    printf("Program name: %s\n", argv[0]);
    for(int i = 1; i < argc; i++) {
        printf("Arg %d: %s\n", i, argv[i]);
    }
}
```

---

## ⚠️ 9. Common Errors & Best Practices

| Error | Reason | Solution |
| :--- | :--- | :--- |
| `strncpy` ke baad `\0` missing | `strncpy` null terminate nahi karta (if src >= n) | Manually `dest[n] = '\0'` |
| `strtok` original string modify | Tokens ke end par `\0` lagata hai | Agar original chahiye, copy karo |
| `sprintf` buffer overflow | Size check nahi | `snprintf` use karo |
| `toupper`/`tolower` header missing | `<ctype.h>` include nahi | `#include <ctype.h>` |
| `sscanf` return check nahi | Failed parse par variables uninitialized | `int ret = sscanf(...); if(ret != expected) { ... }` |
| `str[src] != ''` | Empty char literal invalid | `str[src] != ' '` (space) |
| `strchr` vs `strstr` confusion | Character vs substring | `strchr` = char, `strstr` = substring |

**Best Practices:**
1.  `strncpy` ke baad hamesha `\0` lagao.
2.  User input ke liye `snprintf` use karo.
3.  `strtok` se pehle string copy karo (agar original chahiye).
4.  `sscanf` return value check karo.
5.  String functions ke liye correct header include karo (`<string.h>`, `<ctype.h>`).
6.  Buffer size hamesha source length + 1 (null ke liye).

---

## 📝 10. Summary, Cheat Sheet & Q&A

### 10.1 Summary
*   **Searching & Extraction:** `strstr` (substring), `strchr` (first char), `strrchr` (last char), `strtok` (tokenize), `strncpy` (extract).
*   **Case Conversion:** `toupper`, `tolower` (`<ctype.h>`), loop se string par apply.
*   **Modification:** Replace character (`str[i] = 'X'`), remove whitespace (two-pointer), insert (`strcat`).
*   **Formatting:** `sprintf` (format to string), `snprintf` (safe), `scanf` (stdin input), `sscanf` (string input).
*   **Manipulation Programs:** `strlen`, `strcat`, `strcpy`, `strcmp`, reversal (manual), substring extraction (`strncpy`), finding substring (`strstr`), case conversion (`toupper`).

### 10.2 Cheat Sheet

```c
// Searching & Extraction
char *p = strstr(str, "world");      // Substring
char *c = strchr(str, 'o');          // First char
char *c2 = strrchr(str, 'o');        // Last char
char *t = strtok(str, ",");          // Tokenize (first)
t = strtok(NULL, ",");               // Tokenize (next)
strncpy(dest, str + 6, 5);           // Extract
dest[5] = '\0';                      // Null terminate!

// Case Conversion
str[i] = toupper(str[i]);            // To upper
str[i] = tolower(str[i]);            // To lower

// Formatting
sprintf(buf, "%d", num);             // Format (unsafe)
snprintf(buf, sizeof(buf), "%d", num); // Format (safe)
scanf("%d", &num);                   // Input from stdin
sscanf(data, "Name: %s Age: %d", name, &age); // Input from string

// Manipulation
int len = strlen(str);
strcat(dest, src);
strcpy(dest, src);
int cmp = strcmp(s1, s2);  // 0 = equal
```

### 10.3 Self-Assessment Questions (PDF Answers)

1.  **What function reads formatted input from a string?** (a) `sscanf()`.
2.  **Which function tokenizes a string based on delimiters?** (b) `strtok()`.
3.  **Which function finds first occurrence of a substring?** (a) `strstr()`.
4.  **Which function calculates length of a string?** (c) `strlen()`.
5.  **Which function extracts a substring?** (c) `substr()` *(Note: PDF answer key says "substr()", par standard C mein `substr` nahi hai; `strncpy` use hota hai. Exam mein `strncpy` ya `strstr` hi expected hai).*
6.  **Which functions are used for case conversion?** (a) `toupper()` and `tolower()`.

### 10.4 Terminal Questions (Hints)

1.  **Difference between `strchr()` and `strstr()`?**
    *   *Ans:* `strchr` searches for a **single character** in a string and returns pointer to first occurrence. `strstr` searches for a **substring** and returns pointer to first occurrence of the substring. Example: `strchr("hello", 'l')` → pointer to first 'l'. `strstr("hello", "ll")` → pointer to "ll".
2.  **Purpose of `toupper()` and `tolower()`?**
    *   *Ans:* `toupper(ch)` converts lowercase to uppercase; `tolower(ch)` converts uppercase to lowercase. Single character par kaam karte hain, loop se string par apply karte hain. Example: `toupper('a')` → 'A'.
3.  **Process of modifying a string?**
    *   *Ans:* Direct indexing se character replace (`str[7] = 'P'`), two-pointer approach se whitespace remove, `strcat` se content insert. Example: "Hello, World!" → replace 'W' with 'P' → "Hello, Porld!" → remove space → "Hello,Porld!" → `strcat` "Welcome" → "Hello,Porld!Welcome".

### 10.5 Extra Practice Questions (Exam Special)

1.  Write a program to count occurrences of a character in a string.
2.  Write a program to remove all occurrences of a character from a string.
3.  Write a program to check if a string is palindrome (using `strrev` logic).
4.  Write a program to find the last occurrence of a substring using `strrchr`/`strstr`.
5.  Explain the difference between `sprintf` and `snprintf` with an example.
6.  Write a program to tokenize a string using both space and comma as delimiters.
7.  Why does `strncpy` need manual null termination?
8.  How to convert a string to uppercase without using `toupper()`?

---
> **💡 Bhai ka Gyan:** Exam mein **`strstr`, `strchr`, `strtok`, `strncpy` ke working + output** pakke aate hain. **`sprintf` vs `snprintf`** ka difference aur **`sscanf`** ka syntax yaad rakhna. Case conversion ke liye `<ctype.h>` include karna mat bhoolna. `strncpy` ke baad `\0` manually lagana zaroori hai (common mistake). `strtok` original string modify karta hai. All the best! 🚀

# ⚡ Web Programming - Unit 8: Advanced JavaScript

> **Course:** BCA - Semester 1  
> **Topic:** Literals, Functions, Objects, Arrays, Built-in Objects, Debuggers 

---

## 📑 Table of Contents
1. [Introduction & Objectives](#-1-introduction--objectives)
2. [Literals (8 Types)](#-2-literals-8-types)
3. [Functions (Complete)](#-3-functions-complete)
4. [Objects (Complete)](#-4-objects-complete)
5. [Arrays (Complete)](#-5-arrays-complete)
6. [Built-in Objects (6 Types)](#-6-built-in-objects-6-types)
7. [JavaScript Debuggers (Missing in PDF, Complete)](#-7-javascript-debuggers-missing-in-pdf-complete)
8. [Extra Exam Topics (Hoisting, this, Closures, Prototypes)](#-8-extra-exam-topics-hoisting-this-closures-prototypes)
9. [Summary, Cheat Sheet & Q&A](#-9-summary-cheat-sheet--qa)

---

## 📌 1. Introduction & Objectives

JavaScript web development ka cornerstone hai. Ye unit JavaScript ke **core building blocks** cover karti hai:
*   **Literals:** Data represent karne ke fundamental blocks.
*   **Functions:** Reusable logic blocks.
*   **Objects:** Real-world entities model karna.
*   **Arrays:** Collections store karna.
*   **Built-in Objects:** Date, Math, JSON etc.
*   **Debuggers:** Errors identify aur fix karna.

**Learning Objectives:**
*   Primitive vs composite data types differentiate karna.
*   Function declarations/expressions analyze karna (parameters, return values).
*   Object manipulation techniques implement karna.
*   Built-in objects ka use evaluate karna.
*   Debugging strategy design karna.

---

## 🔤 2. Literals (8 Types)

**Definition:** Literals wo values hain jo code mein **directly** define ki jati hain (bina complex expressions ya function calls ke).

### 2.1 Numeric Literals
Integers ya floating-point numbers.

```javascript
let integerLiteral = 42;      // Integer literal
let floatLiteral = 3.14;      // Floating-point literal
let age = 30;
let price = 19.99;
```

### 2.2 String Literals
Text/characters, single (`'`) ya double (`"`) quotes mein.

```javascript
let singleQuoted = 'Hello, World!';
let doubleQuoted = "JavaScript";
let greeting = 'Hello, there!';
let message = "This is a string.";
```

### 2.3 Boolean Literals
Sirf `true` ya `false`.

```javascript
let isTrue = true;
let isFalse = false;
let isUserLoggedIn = true;
let hasPermission = false;
```

### 2.4 Object Literals
Key-value pairs, curly braces `{}` mein.

```javascript
let person = {
    firstName: 'John',
    lastName: 'Doe',
    age: 30
};

let car = {
    make: 'Toyota',
    model: 'Camry',
    year: 2022
};
```

### 2.5 Array Literals
Ordered lists, square brackets `[]` mein.

```javascript
let colors = ['red', 'green', 'blue'];
let numbers = [1, 2, 3, 4, 5];
```

### 2.6 Regular Expression Literals
Pattern matching ke liye, `/pattern/` ke andar.

```javascript
let regex = /pattern/;
let emailPattern = /^[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,4}$/;
```

### 2.7 Null Literal
Intentional absence of any object value.

```javascript
let emptyValue = null;
let noValue = null;
```

### 2.8 Undefined Literal
Variable declared but value assigned nahi hui.

```javascript
let uninitializedVariable;
let x;
console.log(x); // Output: undefined
```

> [!IMPORTANT]
> **Primitive vs Composite (Exam Important):**
> *   **Primitive:** Number, String, Boolean, Null, Undefined, Symbol, BigInt (immutable, value copy hoti hai).
> *   **Composite:** Object, Array, Function, RegExp (mutable, reference pass hota hai).

---

## ⚙️ 3. Functions (Complete)

**Definition:** Functions reusable blocks of code hain jo input lete hain, task perform karte hain, aur result return karte hain.

### 3.1 Function Declaration (Named)

**Syntax:**
```javascript
function functionName(parameters) {
    // Function body
    return result; // Optional
}
```

**Example (No Parameters):**
```javascript
function greet() {
    console.log('Hello, world!');
}
greet(); // Output: Hello, world!
```

**Example (With Parameters):**
```javascript
function add(x, y) {
    return x + y;
}
let sum = add(5, 3);
console.log(sum); // Output: 8
```

### 3.2 Function Expression (Anonymous)

Function ko variable mein assign karna.

**Syntax:**
```javascript
const functionName = function(parameters) {
    // Function body
    return result;
};
```

**Example:**
```javascript
const multiply = function(x, y) {
    return x * y;
};
let product = multiply(4, 6);
console.log(product); // Output: 24
```

### 3.3 Arrow Function (ES6)

Concise syntax, simple one-liners ke liye.

**Syntax:**
```javascript
const functionName = (parameters) => expression;
```

**Example:**
```javascript
const square = (x) => x * x;
let result = square(7);
console.log(result); // Output: 49
```

**Multi-line Arrow Function:**
```javascript
const add = (x, y) => {
    let sum = x + y;
    return sum;
};
```

### 3.4 Declaration vs Expression vs Arrow (Exam Important)

| Feature | Declaration | Expression | Arrow |
| :--- | :--- | :--- | :--- |
| **Hoisting** | Yes (call before definition) | No | No |
| **Name** | Required | Optional (anonymous) | Optional |
| **`this` binding** | Dynamic | Dynamic | **Lexical** (parent scope) |
| **`arguments` object** | Yes | Yes | No |
| **Use Case** | General functions | Callbacks, IIFE | Short callbacks, `this` preservation |

**Hoisting Example:**
```javascript
sayHi(); // Works! (hoisted)
function sayHi() { console.log("Hi"); }

sayBye(); // Error! (not hoisted)
const sayBye = function() { console.log("Bye"); };
```

> [!NOTE]
> **PDF mein mention:** "Arrow Functions are concise and have lexical scoping for `this`. They are suitable for simple functions."

---

## 📦 4. Objects (Complete)

**Definition:** Objects key-value pairs ka collection hain. Real-world entities model karne ke liye use hote hain.

### 4.1 Object Syntax

```javascript
let myObject = {
    key1: value1,
    key2: value2,
    // ...more key-value pairs...
};
```

*   **Keys (Properties):** Strings ya symbols (ES6+).
*   **Values:** Koi bhi data type (string, number, array, function, object).

**Example:**
```javascript
let person = {
    firstName: "John",
    lastName: "Doe",
    age: 30,
    isStudent: false
};
```

### 4.2 Accessing Properties

**Dot Notation:**
```javascript
console.log(person.firstName); // Output: John
```

**Bracket Notation:**
```javascript
console.log(person['lastName']); // Output: Doe
```

> **Difference:** Bracket notation mein dynamic keys use kar sakte hain (`person[keyVar]`), dot notation mein nahi.

### 4.3 Adding & Modifying Properties

```javascript
person.country = "USA";  // Adding new property
person.age = 31;         // Modifying existing property
```

### 4.4 Nested Objects

```javascript
let student = {
    firstName: "Alice",
    lastName: "Johnson",
    contact: {
        email: "alice@example.com",
        phone: "123-456-7890"
    }
};
console.log(student.contact.email); // alice@example.com
```

### 4.5 Methods (Functions in Objects)

```javascript
let circle = {
    radius: 5,
    calculateArea: function() {
        return Math.PI * this.radius * this.radius;
    }
};
console.log(circle.calculateArea()); // Output: 78.54
```

*   **`this` keyword:** Method ke andar current object ko refer karta hai.

### 4.6 ES6 Object Shorthand

**Property Shorthand:**
```javascript
let name = "John";
let age = 30;
let person = { name, age };  // { name: "John", age: 30 }
```

**Method Shorthand:**
```javascript
let person = {
    name: "John",
    age: 30,
    greet() {  // instead of greet: function()
        console.log(`Hello, my name is ${this.name} and I'm ${this.age} years old.`);
    }
};
person.greet();
```

> [!TIP]
> **Exam Important:** Object ke andar `this` keyword method ke current object ko point karta hai. Arrow function ke andar `this` lexical hota hai (parent ka `this`).

---

## 📊 5. Arrays (Complete)

**Definition:** Arrays ordered, indexed collections hain. Multiple data types ke elements store kar sakte hain.

### 5.1 Array Syntax

```javascript
let myArray = [element1, element2, element3];
```

**Example:**
```javascript
let fruits = ["apple", "banana", "cherry", "date"];
```

### 5.2 Accessing Elements

```javascript
console.log(fruits[0]); // Output: apple
console.log(fruits[2]); // Output: cherry
```

*   **Zero-based indexing:** Pehla element index 0 par hota hai.

### 5.3 Array Properties & Methods (PDF)

| Method/Property | Description | Example |
| :--- | :--- | :--- |
| **`length`** | Number of elements. | `fruits.length` → 4 |
| **`push()`** | End mein elements add. | `fruits.push("grape")` |
| **`pop()`** | Last element remove + return. | `fruits.pop()` → "grape" |
| **`shift()`** | First element remove + return. | `fruits.shift()` → "apple" |
| **`unshift()`** | Beginning mein elements add. | `fruits.unshift("kiwi")` |
| **`splice()`** | Add/remove/replace at index. | `fruits.splice(2, 1, "strawberry")` |
| **`concat()`** | Arrays combine (new array). | `fruits.concat(moreFruits)` |

**Detailed Examples:**

```javascript
let fruits = ["apple", "banana", "cherry", "date"];

// length
console.log(fruits.length); // 4

// push (add end)
fruits.push("grape");
// ["apple", "banana", "cherry", "date", "grape"]

// pop (remove end)
let lastFruit = fruits.pop(); // "grape"
// ["apple", "banana", "cherry", "date"]

// shift (remove first)
let firstFruit = fruits.shift(); // "apple"
// ["banana", "cherry", "date"]

// unshift (add beginning)
fruits.unshift("kiwi", "grapefruit");
// ["kiwi", "grapefruit", "banana", "cherry", "date"]

// splice (remove 1 at index 2, add "strawberry")
fruits.splice(2, 1, "strawberry");
// ["kiwi", "grapefruit", "strawberry", "cherry", "date"]

// concat
let moreFruits = ["pear", "orange"];
let combined = fruits.concat(moreFruits);
// ["kiwi", "grapefruit", "strawberry", "cherry", "date", "pear", "orange"]
```

### 5.4 Extra Array Methods (Exam Special)

| Method | Description | Example |
| :--- | :--- | :--- |
| **`slice(start, end)`** | Subarray (non-mutating). | `arr.slice(1, 3)` |
| **`indexOf(item)`** | Index of first occurrence (-1 if not found). | `arr.indexOf("banana")` |
| **`includes(item)`** | Boolean (item exists?). | `arr.includes("apple")` |
| **`forEach(callback)`** | Loop over elements. | `arr.forEach(x => console.log(x))` |
| **`map(callback)`** | Transform elements (new array). | `arr.map(x => x * 2)` |
| **`filter(callback)`** | Select elements (new array). | `arr.filter(x => x > 5)` |
| **`reduce(callback, init)`** | Single value reduce. | `arr.reduce((a, b) => a + b, 0)` |
| **`reverse()`** | Reverse in-place. | `arr.reverse()` |
| **`join(separator)`** | Array to string. | `arr.join("-")` |
| **`sort()`** | Sort elements. | `arr.sort()` |

---

## 🧰 6. Built-in Objects (6 Types)

Built-in objects core JavaScript language ka part hain, globally available.

### 6.1 Math Object
Mathematical operations aur constants.

```javascript
console.log(Math.PI);        // 3.141592653589793
console.log(Math.sqrt(16));  // 4
console.log(Math.random());  // Random 0-1
console.log(Math.floor(4.7)); // 4
console.log(Math.ceil(4.3));  // 5
console.log(Math.max(1, 5, 3)); // 5
console.log(Math.pow(2, 3));  // 8
```

### 6.2 Date Object
Dates aur times ke saath kaam.

```javascript
const currentDate = new Date();
console.log(currentDate); // Current date and time

// Specific date
const birthday = new Date("1995-12-17");
console.log(birthday.getFullYear()); // 1995
console.log(birthday.getMonth());    // 11 (December, 0-indexed)
console.log(birthday.getDate());     // 17
```

### 6.3 String Object
Strings primitive hain, par String object methods use kar sakte hain.

```javascript
let greeting = 'Hello, World!';
console.log(greeting.length);        // 13
console.log(greeting.toUpperCase()); // HELLO, WORLD!
console.log(greeting.indexOf('World')); // 7
console.log(greeting.slice(0, 5));   // "Hello"
console.log(greeting.replace('World', 'JS')); // "Hello, JS!"
console.log(greeting.split(', '));   // ["Hello", "World!"]
```

### 6.4 Array Object
Arrays objects hain with methods.

```javascript
let numbers = [1, 2, 3, 4, 5];
console.log(numbers.length);    // 5
console.log(numbers.reverse()); // [5, 4, 3, 2, 1]
console.log(numbers.join('-')); // "5-4-3-2-1"
```

### 6.5 JSON Object
JSON parsing aur stringifying.

```javascript
// Parse (string → object)
let jsonData = '{"name": "John", "age": 30}';
let parsedData = JSON.parse(jsonData);
console.log(parsedData.name); // "John"

// Stringify (object → string)
let person = { name: 'Alice', age: 25 };
let jsonString = JSON.stringify(person);
console.log(jsonString); // '{"name":"Alice","age":25}'
```

> [!IMPORTANT]
> **Exam Important:** `JSON.parse()` string ko object mein convert karta hai, `JSON.stringify()` object ko string mein. APIs se data lene/ bhejne mein use hota hai.

### 6.6 RegExp Object
Regular expressions for pattern matching.

```javascript
let pattern = /[0-9]+/;
let str = 'There are 42 apples in the basket.';
console.log(pattern.test(str)); // true

// Or with constructor
let regex = new RegExp('[0-9]+');
console.log(regex.test(str)); // true
```

---

## 🐞 7. JavaScript Debuggers (Missing in PDF, Complete)

> [!WARNING]
> PDF mein ye section cut ho gaya tha (page 17 ke baad). Ye standard exam content hai.

**Debugging kya hai?** Code mein errors (bugs) identify, isolate, aur fix karne ka process.

### 7.1 Common Debugging Methods

| Method | Description |
| :--- | :--- |
| **`console.log()`** | Print values to console (simplest debugging). |
| **Browser DevTools** | Chrome/Firefox mein F12 → Sources tab. |
| **Breakpoints** | Code execution ko pause karna specific line par. |
| **Step Over/Into/Out** | Code ko line-by-line execute karna. |
| **Watch Expressions** | Variables ki values track karna. |
| **Call Stack** | Function call history dekhna. |

### 7.2 Browser DevTools (Chrome)

**Open:** F12 ya Right-click → Inspect → Sources tab.

**Features:**
*   **Breakpoints:** Line number par click karke pause.
*   **Scope:** Local/Global variables inspect.
*   **Console:** `console.log`, `console.error`, `console.warn`.
*   **Network:** API requests monitor.
*   **Elements:** DOM inspect.

### 7.3 Debugging Statements

```javascript
console.log("Value:", x);        // Normal log
console.error("Error!");          // Error log (red)
console.warn("Warning!");         // Warning (yellow)
console.table([{a:1}, {a:2}]);   // Table format
console.time("timer");            // Start timer
console.timeEnd("timer");         // End timer
debugger;                         // Pause execution (if DevTools open)
```

**`debugger` Statement:** Code mein `debugger;` likhne se browser DevTools open hone par execution wahan pause ho jata hai.

### 7.4 Common Errors & Debugging

| Error Type | Example | Debugging |
| :--- | :--- | :--- |
| **Syntax Error** | Missing bracket | Check syntax (DevTools console). |
| **Reference Error** | Undefined variable | Check variable name/scope. |
| **Type Error** | `null.foo` | Check null/undefined. |
| **Logic Error** | Wrong formula | Use breakpoints, step through. |

### 7.5 Debugging Best Practices

1.  **Reproduce the bug:** Consistent steps to trigger.
2.  **Isolate the problem:** Minimal code that shows bug.
3.  **Use breakpoints:** Don't rely only on `console.log`.
4.  **Check assumptions:** Variable values, types.
5.  **Read error messages:** Stack trace gives clues.
6.  **Rubber duck debugging:** Explain code to a toy duck (or friend).
7.  **Version control:** `git diff` to see changes.

> [!TIP]
> **Exam Answer:** "Debugging is the process of identifying, isolating, and fixing errors in code. Tools include `console.log()`, browser DevTools (breakpoints, step execution, watch expressions), and the `debugger` statement. Common errors: syntax, reference, type, and logic errors."

---

## 📊 8. Extra Exam Topics (Hoisting, this, Closures, Prototypes)

> [!IMPORTANT]
> Ye topics PDF mein nahi hain, par exams mein pakke aate hain.

### 8.1 Hoisting (Functions & Variables)

**Function Declarations:** Fully hoisted (call before definition).
```javascript
sayHi(); // Works!
function sayHi() { console.log("Hi"); }
```

**Function Expressions:** Not hoisted.
```javascript
sayBye(); // Error!
const sayBye = function() { console.log("Bye"); };
```

**`var` vs `let`/`const`:**
```javascript
console.log(a); // undefined (var hoisted, initialized)
var a = 5;

console.log(b); // ReferenceError (TDZ)
let b = 10;
```

### 8.2 `this` Keyword

| Context | `this` refers to |
| :--- | :--- |
| **Global scope** | `window` (browser) / `global` (Node.js) |
| **Object method** | The object itself |
| **Regular function** | `window` (non-strict) / `undefined` (strict) |
| **Arrow function** | Lexical (parent scope's `this`) |
| **Constructor** | New object being created |
| **Event handler** | Element that received event |

**Example:**
```javascript
let person = {
    name: "John",
    greet: function() {
        console.log(this.name); // "John"
    },
    greetArrow: () => {
        console.log(this.name); // undefined (lexical this)
    }
};
person.greet();      // John
person.greetArrow(); // undefined
```

### 8.3 Closures

**Definition:** A closure is a function that "remembers" variables from its lexical scope even after the outer function has returned.

```javascript
function counter() {
    let count = 0;
    return function() {
        count++;
        return count;
    };
}

const increment = counter();
console.log(increment()); // 1
console.log(increment()); // 2
console.log(increment()); // 3
```

*   `count` variable closure mein "captured" hai.
*   Har call mein `count` preserve hota hai.

### 8.4 Prototypes

**Definition:** JavaScript prototype-based inheritance use karti hai. Har object ka ek prototype hota hai.

```javascript
function Person(name, age) {
    this.name = name;
    this.age = age;
}

Person.prototype.greet = function() {
    console.log(`Hello, I'm ${this.name}`);
};

let john = new Person("John", 30);
john.greet(); // Hello, I'm John
```

*   `Person.prototype` par methods add karke sab instances ko de sakte hain.
*   **ES6 Classes:** `class Person { ... }` (syntactic sugar over prototypes).

### 8.5 Event Handling Basics

```javascript
// HTML: <button id="btn">Click</button>

let btn = document.getElementById("btn");
btn.addEventListener("click", function() {
    console.log("Button clicked!");
});

// Or inline
btn.onclick = () => console.log("Clicked!");
```

### 8.6 DOM Manipulation Basics

```javascript
// Select element
let el = document.getElementById("myId");
let el2 = document.querySelector(".myClass");

// Change content
el.innerHTML = "<b>New content</b>";
el.textContent = "Plain text";

// Change style
el.style.color = "red";
el.style.backgroundColor = "yellow";

// Add/remove class
el.classList.add("active");
el.classList.remove("hidden");
```

---

## 📝 9. Summary, Cheat Sheet & Q&A

### 9.1 Summary
*   **Literals:** Numeric, String, Boolean, Object, Array, RegExp, Null, Undefined.
*   **Functions:** Declarations (hoisted), Expressions (not hoisted), Arrow (lexical `this`).
*   **Objects:** Key-value pairs, dot/bracket notation, nested, methods, ES6 shorthand.
*   **Arrays:** Ordered, zero-indexed, methods (`push`, `pop`, `shift`, `unshift`, `splice`, `concat`, `length`).
*   **Built-in Objects:** Math (constants/methods), Date (dates/times), String (methods), Array (methods), JSON (parse/stringify), RegExp (patterns).
*   **Debuggers:** `console.log`, DevTools, breakpoints, `debugger` statement.
*   **Extra:** Hoisting, `this`, closures, prototypes, DOM manipulation.

### 9.2 Cheat Sheet

```javascript
// Literals
let num = 42, str = "Hi", bool = true, obj = {a:1}, arr = [1,2], regex = /pat/, n = null, u;

// Functions
function f(a, b) { return a + b; }       // Declaration
const f2 = function(a) { return a; };    // Expression
const f3 = (a) => a * 2;                 // Arrow

// Objects
let person = { name: "John", age: 30 };
person.name; person["age"];
person.city = "NYC";  // Add
person.age = 31;      // Modify

// Arrays
let arr = [1, 2, 3];
arr.length; arr.push(4); arr.pop(); arr.shift(); arr.unshift(0);
arr.splice(1, 1, 99); arr.concat([4,5]); arr.slice(0, 2);

// Built-in
Math.PI; Math.sqrt(16); Math.random();
new Date();
"Hello".toUpperCase(); "Hello".indexOf("l");
JSON.parse('{"a":1}'); JSON.stringify({a:1});
/[0-9]+/.test("abc123");  // true

// Debugging
console.log(x);
debugger;  // pause in DevTools
```

### 9.3 Self-Assessment Questions (PDF Answers)
*Note: PDF mein SAQs ke answers cut hain, par yahan standard answers diye hain.*

1.  **What are literals?** Direct values defined in code (numbers, strings, booleans, objects, arrays, etc.).
2.  **Difference between primitive and composite data types?** Primitives (Number, String, Boolean, Null, Undefined) are immutable, copied by value. Composite (Object, Array, Function) are mutable, copied by reference.
3.  **What is a function declaration?** A named function defined with `function` keyword, hoisted.
4.  **Difference between function declaration and expression?** Declaration is hoisted; expression is not.
5.  **What is an arrow function?** ES6 concise function syntax with lexical `this`.
6.  **How to access object properties?** Dot notation (`obj.prop`) or bracket notation (`obj["prop"]`).
7.  **What are array methods?** `push`, `pop`, `shift`, `unshift`, `splice`, `concat`, `length`.
8.  **What is JSON?** JavaScript Object Notation, for data exchange. `JSON.parse()` and `JSON.stringify()`.
9.  **What is the Math object used for?** Mathematical constants and functions (`PI`, `sqrt`, `random`, etc.).
10. **What is a debugger?** Tool to identify and fix errors (DevTools, breakpoints, `console.log`).

### 9.4 Terminal Questions (Hints)
1.  **Explain the types of literals in JavaScript.** (Refer Section 2)
2.  **Differentiate between function declaration, expression, and arrow function.** (Refer Section 3.4)
3.  **Explain objects and how to access/modify properties.** (Refer Section 4)
4.  **Explain array methods with examples.** (Refer Section 5.3)
5.  **Explain built-in objects (Math, Date, JSON) with examples.** (Refer Section 6)
6.  **What is debugging? Explain common debugging techniques.** (Refer Section 7)
7.  **What is hoisting?** (Refer Section 8.1)

### 9.5 Extra Practice Questions (Exam Special)
1.  Write a function to check if a number is prime.
2.  Create an object for a student with name, age, and a method to print details.
3.  Write a program to find the maximum element in an array.
4.  What is the difference between `map()` and `forEach()`?
5.  Explain closure with an example.
6.  What is the output of `typeof null`? (Answer: "object" - historic bug)
7.  Explain `JSON.parse()` and `JSON.stringify()` with examples.
8.  What is the difference between `==` and `===`?

---
> **💡 Bhai ka Gyan:** Exam mein **Literals (types)**, **Functions (declaration vs expression vs arrow)**, **Objects (access, modify, nested, methods)**, **Array methods (`push`, `pop`, `splice`, `concat`)**, **Built-in Objects (Math, Date, JSON)**, aur **Debugging (DevTools, breakpoints)** ke questions pakke aate hain. Hoisting, `this`, aur closures extra practice kar lena. JSON `parse`/`stringify` ka syntax yaad rakhna. All the best! 🚀

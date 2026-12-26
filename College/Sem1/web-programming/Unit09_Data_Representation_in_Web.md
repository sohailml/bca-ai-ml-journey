# 📦 Web Programming - Unit 9: Data Representation in Web

> **Course:** BCA - Semester 1  
> **Topic:** JSON, Syntax, Data Types, Parsing (JSON.parse), Stringify (JSON.stringify)

---

## 📑 Table of Contents
1. [Introduction & Objectives](#-1-introduction--objectives)
2. [Overview of JSON](#-2-overview-of-json)
3. [Applications of JSON](#-3-applications-of-json)
4. [Advantages of JSON](#-4-advantages-of-json)
5. [Disadvantages of JSON](#-5-disadvantages-of-json)
6. [JSON Syntax (3 Rules)](#-6-json-syntax-3-rules)
7. [JSON Data Types (7 Types)](#-7-json-data-types-7-types)
8. [Parsing in JSON (`JSON.parse`)](#-8-parsing-in-json-jsonparse)
9. [Stringify (`JSON.stringify`)](#-9-stringify-jsonstringify)
10. [JSON vs XML (Exam Important)](#-10-json-vs-xml-exam-important)
11. [JSON vs JavaScript Objects (Exam Important)](#-11-json-vs-javascript-objects-exam-important)
12. [Extra Exam Topics (Deep Clone, Error Handling, AJAX, JSONP)](#-12-extra-exam-topics-deep-clone-error-handling-ajax-jsonp)
13. [Summary, Cheat Sheet & Q&A](#-13-summary-cheat-sheet--qa)

---

## 📌 1. Introduction & Objectives

Digital age mein **data exchange** aur **communication** between applications fundamental hai. **JSON (JavaScript Object Notation)** ek cornerstone technology hai.

*   **JSON kya hai?** Lightweight, human-readable **data interchange format**.
*   **Origin:** JavaScript se derived, par **language-independent** (almost any programming language mein use ho sakta hai).
*   **Use:** Web applications, APIs (Application Programming Interfaces), data storage, configuration files.

**Learning Objectives:**
*   JSON ke fundamental concepts (origins, purpose, key characteristics) samajhna.
*   JSON data types (strings, numbers, booleans, objects, arrays) explain karna.
*   JSON parsing (JSON data ko usable data structures mein convert karna) apply karna.
*   JSON data structures critically evaluate karna (objects vs arrays relationships).
*   Data structures ko JSON format mein stringify karna (transmission/storage ke liye).

---

## 🌟 2. Overview of JSON

**Definition:** JSON (JavaScript Object Notation) ek **lightweight data interchange format** hai jo **server aur web application** ke beech data transmission ke liye standard ban gaya hai.

**Key Characteristics (PDF):**

| # | Characteristic | Explanation |
| :--- | :--- | :--- |
| **1** | **Lightweight** | Minimalistic syntax → reduced data size → low latency networks ke liye excellent. |
| **2** | **Human-Readable** | Text-based format, straightforward conventions → developers/analysts easily read/write. |
| **3** | **Language-Independent** | JavaScript, Python, Java, Ruby, etc. — sab mein use ho sakta hai. Systems ke beech seamless communication. |
| **4** | **Data Structure** | Objects, arrays, strings, numbers, booleans, null — complex data hierarchies aur nested structures handle kar sakta hai. |

> [!NOTE]
> **JSON vs XML:** JSON ne XML (Extensible Markup Language) ka **simpler aur more readable alternative** ke roop mein emerge kiya.

---

## 🚀 3. Applications of JSON

PDF ke according 5 main applications:

| # | Application | Explanation |
| :--- | :--- | :--- |
| **1** | **Web APIs** | Web services/applications ke beech data exchange. JavaScript compatibility ki wajah se preferred. |
| **2** | **Configuration Files** | Software settings, preferences, options store karne ke liye (readable + easy to edit). |
| **3** | **Data Storage** | Semi-structured/unstructured data databases ya data files mein store. Data formats evolve ho sakte hain without breaking compatibility. |
| **4** | **Serialization** | Complex data structures ko transmit/store karne ke liye format mein convert karna. JSON preferred format hai. |
| **5** | **Data Interchange** | Different systems/platforms ke beech data exchange. Disparate software components integrate karna. |

---

## ✅ 4. Advantages of JSON (5 Points)

| # | Advantage | Explanation |
| :--- | :--- | :--- |
| **1** | **Human-Readable** | Simple, intuitive syntax (programming languages ke data structures jaisa). Debugging, troubleshooting, data structure understanding aasan. |
| **2** | **Lightweight** | Concise syntax, no unnecessary elements → smaller data payloads. Limited bandwidth/high latency networks ke liye crucial. |
| **3** | **Language-Independent** | Almost any programming language mein use ho sakta hai (JavaScript, Python, Ruby, Java, C#, PHP). Serialize in one language, deserialize in another. |
| **4** | **Data Structure Flexibility** | Wide range of data structures (strings, numbers, booleans, objects, arrays, null). Nested objects/arrays → complex hierarchical data. |
| **5** | **Widely Supported** | Extensive support across programming languages/libraries. Built-in support + third-party libraries (validation, transformation, manipulation). |

---

## ⚠️ 5. Disadvantages of JSON (4 Points)

| # | Disadvantage | Explanation |
| :--- | :--- | :--- |
| **1** | **Lack of Schema** | Built-in schema definition nahi hai (XML/databases ki tarah). Data structure constraints enforce karne ka standardized way nahi. Developers ko manually ensure karna padta hai → data integrity issues possible. |
| **2** | **Limited Data Types** | Simple native types: strings, numbers, booleans, objects, arrays, null. Specialized types (dates, binary data, custom enumerations) ke liye custom serialization/deserialization logic chahiye. |
| **3** | **No Comments** | JSON mein comments support nahi hain. Documentation ke liye external docs/conventions par depend karna padta hai. |
| **4** | **Security Concerns** | Untrusted sources se JSON parse karte waqt **JSON injection** vulnerability possible (SQL injection jaisa). Proper sanitization/validation zaroori. |

> [!WARNING]
> **JSON Injection:** User-provided JSON data manipulate hokar unintended actions execute kar sakta hai ya unauthorized data access kar sakta hai. Input validation + sanitization must.

---

## 📝 6. JSON Syntax (3 Rules)

JSON ki basic syntax JavaScript syntax ka subset hai:

### Rule 1: Data Represented in Name/Value Pairs

*   **Name (key):** Always string, double quotes (`""`) mein enclosed, followed by colon (`:`).
*   **Value:** Corresponding data.

```json
{
    "name": "John",
    "age": 30,
    "isStudent": false
}
```
*   `"name"`, `"age"`, `"isStudent"` → names (keys).
*   `"John"`, `30`, `false` → values.

### Rule 2: Curly Braces `{}` Hold Objects

*   Objects = collections of name/value pairs.
*   Pairs commas (`,`) se separated.
*   Nested objects possible.

```json
{
    "person": {
        "name": "John",
        "age": 30
    }
}
```
*   Outer `{}` = object with key `"person"`.
*   `"person"` ki value = inner object `{ "name": "John", "age": 30 }`.

### Rule 3: Square Brackets `[]` Hold Arrays

*   Arrays = ordered lists of values.
*   Values commas (`,`) se separated.

```json
{
    "fruits": ["apple", "banana", "orange"]
}
```
*   `"fruits"` key → array of fruits.

> [!IMPORTANT]
> **Exam Important (Syntax Rules):**
> *   Keys **always double quotes** mein (`"name"`, not `name`).
> *   Values: strings double quotes mein, numbers/booleans/null **without quotes**.
> *   Trailing commas **not allowed** (last element ke baad comma nahi).
> *   Single quotes (`'name'`) **invalid** JSON (JavaScript mein valid, par JSON mein nahi).

### 6.1 Full JavaScript Example (PDF)

```javascript
// Example JSON data
var jsonData = `{
  "name": "John",
  "age": 30,
  "isStudent": false,
  "fruits": ["apple", "banana", "orange"],
  "address": null
}`;

// Parsing JSON data into a JavaScript object
var data = JSON.parse(jsonData);

// Accessing JSON data
console.log("Name:", data.name);
console.log("Age:", data.age);
console.log("Is Student:", data.isStudent);
console.log("Fruits:", data.fruits);
console.log("Address:", data.address);

// Modifying JSON data
data.age = 31;

// Converting JavaScript object back to JSON
var updatedJson = JSON.stringify(data, null, 2);
console.log("\nUpdated JSON:\n" + updatedJson);
```

**Step-by-Step Explanation:**
1.  **`jsonData`:** Multiline string (backticks `` ` ``) mein JSON-formatted data. Person's info (name, age, student status, fruits, address).
2.  **`JSON.parse(jsonData)`:** JSON string → JavaScript object (`data`).
3.  **Accessing:** Dot notation (`data.name`, `data.age`, etc.).
4.  **Modifying:** `data.age = 31` (object property update).
5.  **`JSON.stringify(data, null, 2)`:** Object → JSON string. `null` = no replacer, `2` = indentation spaces (readability).

> [!NOTE]
> **PDF mein ek chhoti galti:** Code snippet mein `updatedJson` variable define nahi kiya tha, par `console.log` mein use kiya. Sahi hai `JSON.stringify(data, null, 2)` directly use karna.

---

## 🔢 7. JSON Data Types (7 Types)

| # | Type | Syntax | Example |
| :--- | :--- | :--- | :--- |
| **1** | **String** | Double quotes `""` mein | `{"name": "John", "city": "New York"}` |
| **2** | **Number** | Integers ya floating-point, **without quotes** | `{"age": 30, "price": 9.99}` |
| **3** | **Boolean** | `true` ya `false` (without quotes) | `{"isStudent": true, "isActive": false}` |
| **4** | **Object** | Curly braces `{}`, key-value pairs | `{"person": {"name": "John", "age": 30}}` |
| **5** | **Array** | Square brackets `[]`, ordered list | `{"fruits": ["apple", "banana"], "mixed": [1, "two", false, null]}` |
| **6** | **Null** | `null` keyword (without quotes) | `{"address": null}` |
| **7** | **Whitespace** | Spaces, tabs, newlines (readability ke liye, meaning ke liye significant nahi) | `{ "name": "John" }` (formatting) |

**Detailed Examples:**

**String:**
```json
{
    "name": "John",
    "city": "New York"
}
```

**Number:**
```json
{
    "age": 30,
    "price": 9.99
}
```

**Boolean:**
```json
{
    "isStudent": true,
    "isActive": false
}
```

**Object (Nested):**
```json
{
  "person": {
    "name": "John",
    "age": 30
  },
  "address": {
    "city": "New York",
    "zipcode": "10001"
  }
}
```

**Array (Mixed Types):**
```json
{
  "fruits": ["apple", "banana", "orange"],
  "numbers": [1, 2, 3, 4, 5],
  "mixed": [1, "two", false, null]
}
```

**Null:**
```json
{
  "address": null
}
```

> [!IMPORTANT]
> **Exam Important:** JSON mein **dates** ka koi native type nahi hai. Dates ko **strings** (ISO 8601 format: `"2024-01-15T10:30:00Z"`) ke roop mein represent karte hain.

---

## 🔄 8. Parsing in JSON (`JSON.parse`)

**Definition:** Parsing = JSON-formatted **string** ko **data structure** (object/array) mein convert karna, jise programming language mein easily manipulate/access kar sakein.

### 8.1 Parsing Process

1.  **Input:** JSON-formatted string (HTTP response, file, user input).
    *   Must adhere to JSON syntax rules (double quotes, correct nesting, proper commas).
2.  **Parsing:** Parser (built-in ya library) string ke characters read karta hai, JSON structure interpret karta hai, corresponding data objects/structure memory mein create karta hai.
3.  **Output:** Data structure (objects, arrays, strings, numbers, booleans, null).
4.  **Access & Manipulate:** Parsed data ko normal data ki tarah access/modify kar sakte hain.

### 8.2 `JSON.parse()` Syntax

```javascript
JSON.parse(string, function)
```

**Parameters:**
*   **`string` (Required):** JSON format mein likhi string.
*   **`function` (Optional):** Transform results ke liye. Har item ke liye call hota hai (replacer/reviver function).

**Return Value:** Given JSON text ke corresponding object.

### 8.3 Examples (PDF)

**Basic Example:**
```javascript
let obj = JSON.parse('{"var1":"Web","var2":"Programming!"}');
console.log(obj.var1 + " " + obj.var2);
// Output: Web Programming!
```

**Web Server Example:**
```javascript
// Store JSON data in a JS variable
var json = '{"name": "Peter", "age": 22, "country": "United States"}';

// Converting JSON-encoded string to JS object
var obj = JSON.parse(json);

// Accessing individual values
alert(obj.name);     // Outputs: Peter
alert(obj.age);      // Outputs: 22
alert(obj.country);  // Outputs: United States
```

**With Reviver Function (Optional):**
```javascript
var json = '{"name": "John", "birthdate": "1990-01-15"}';
var obj = JSON.parse(json, function(key, value) {
    if (key === "birthdate") {
        return new Date(value);  // Convert string to Date object
    }
    return value;
});
console.log(obj.birthdate instanceof Date); // true
```

> [!WARNING]
> **Invalid JSON → Error:** Agar string invalid JSON hai (e.g., single quotes, trailing comma, unquoted keys), toh `JSON.parse()` **SyntaxError** throw karta hai. Isliye `try-catch` use karna chahiye.

---

## 📤 9. Stringify (`JSON.stringify`)

**Definition:** `JSON.stringify()` = JavaScript object/value ko **JSON-formatted string** mein convert karna. Ise **serialization** kehte hain.

**Use:** Data ko transmit, store, ya share karne ke liye format mein convert karna.

### 9.1 `JSON.stringify()` Syntax

```javascript
JSON.stringify(value, replacer, space)
```

**Parameters:**
*   **`value` (Required):** JavaScript object/value jo JSON string mein convert karna hai.
*   **`replacer` (Optional):** Function ya array — serialization customize karta hai ya properties filter karta hai. `null` ya omit kar sakte hain.
*   **`space` (Optional):** String ya number — whitespace/indentation add karta hai (readability ke liye). `null`, string, ya number (0 = no spacing).

### 9.2 Example 1: Basic Usage

```javascript
const person = {
    name: "John",
    age: 30,
    isStudent: false
};

const jsonString = JSON.stringify(person);
console.log(jsonString);
// Output: {"name":"John","age":30,"isStudent":false}
```

### 9.3 Example 2: Replacer Function + Space

```javascript
const person = {
    name: "John",
    age: 30,
    isStudent: false,
    address: {
        city: "New York",
        postalCode: "10001"
    }
};

const jsonString = JSON.stringify(person, (key, value) => {
    if (key === "postalCode") {
        return undefined;  // Filter out 'postalCode'
    }
    return value;
}, 2);

console.log(jsonString);
```

**Output:**
```json
{
  "name": "John",
  "age": 30,
  "isStudent": false,
  "address": {
    "city": "New York"
  }
}
```

*   **Replacer:** `postalCode` property filter out ho gayi (`undefined` return karke).
*   **Space:** `2` → 2-space indentation (readable output).

### 9.4 Replacer as Array

```javascript
JSON.stringify(person, ["name", "age"]);
// Only "name" and "age" properties included
// Output: {"name":"John","age":30}
```

### 9.5 Space Parameter Values

| `space` Value | Indentation |
| :--- | :--- |
| `null` / omitted | No whitespace (compact) |
| `0` | No whitespace |
| `2` | 2 spaces |
| `"  "` (string) | 2-space string |
| `"\t"` | Tab character |

> [!TIP]
> **Pretty Print:** `JSON.stringify(data, null, 2)` — most common for readable output (logs, debugging).

---

## ⚔️ 10. JSON vs XML (Exam Important)

> [!IMPORTANT]
> PDF mein JSON aur XML ka comparison mention hai (JSON = XML ka simpler alternative). Exams mein detailed comparison aata hai.

| Feature | JSON | XML |
| :--- | :--- | :--- |
| **Full Form** | JavaScript Object Notation | eXtensible Markup Language |
| **Format** | Text-based, data-oriented | Markup, document-oriented |
| **Syntax** | `{ "key": "value" }` | `<tag>value</tag>` |
| **Size** | Compact, lightweight | Verbose, larger |
| **Readability** | High (developers) | High (structured docs) |
| **Parsing** | Fast (built-in `JSON.parse`) | Slower (DOM/SAX parsers) |
| **Data Types** | Strings, numbers, booleans, arrays, objects, null | Text only (types via schema) |
| **Schema** | No built-in | XSD, DTD available |
| **Comments** | Not supported | Supported (`<!-- -->`) |
| **Namespaces** | Not supported | Supported |
| **Language Support** | Almost all languages | Almost all languages |
| **Use Case** | APIs, config, data exchange | Documents, config, SOAP |

**Example Comparison:**

**JSON:**
```json
{
  "name": "John",
  "age": 30
}
```

**XML:**
```xml
<person>
  <name>John</name>
  <age>30</age>
</person>
```

**Verdict:** JSON **simpler, lighter, faster** — modern APIs ke liye preferred. XML **more structured, schema-validated** — complex documents ke liye.

---

## ⚔️ 11. JSON vs JavaScript Objects (Exam Important)

| Feature | JSON | JavaScript Object |
| :--- | :--- | :--- |
| **Type** | Text/string format | In-memory data structure |
| **Keys** | **Must be** double-quoted strings | Can be unquoted (identifier) |
| **Strings** | Double quotes only (`"`) | Single or double quotes |
| **Trailing Comma** | Not allowed | Allowed |
| **Comments** | Not allowed | Allowed |
| **Undefined** | Not valid | Valid value |
| **Functions** | Not allowed | Allowed as methods |
| **Date Objects** | Not valid (strings only) | Valid |
| **Usage** | Data interchange | Programming |

**Example:**

**JavaScript Object (valid):**
```javascript
const obj = {
    name: 'John',        // single quotes OK
    age: 30,
    greet: function() {  // method OK
        console.log("Hi");
    },
    // trailing comma OK
};
```

**JSON (same data, valid):**
```json
{
    "name": "John",
    "age": 30
}
```
*   Single quotes → invalid
*   Functions → invalid
*   Trailing comma → invalid

> [!NOTE]
> **Conversion:** `JSON.stringify()` se JS object → JSON string. `JSON.parse()` se JSON string → JS object.

---

## 🧠 12. Extra Exam Topics (Deep Clone, Error Handling, AJAX, JSONP)

> [!IMPORTANT]
> Ye topics PDF mein nahi hain, par exams mein pakke aate hain.

### 12.1 Deep Clone using JSON

**Shallow Clone:** `{...obj}` — nested objects reference share karte hain.
**Deep Clone:** Nested objects bhi copy ho jayein.

```javascript
const original = { name: "John", address: { city: "NYC" } };

// Deep clone via JSON
const clone = JSON.parse(JSON.stringify(original));

clone.address.city = "LA";
console.log(original.address.city); // "NYC" (unchanged)
```

**Limitations:**
*   Functions, `undefined`, `Symbol` → lost.
*   `Date` → string ban jata hai.
*   `NaN`, `Infinity` → `null` ban jata hai.
*   Circular references → error.

### 12.2 Error Handling in JSON.parse

```javascript
try {
    const data = JSON.parse(invalidJsonString);
} catch (error) {
    console.error("Invalid JSON:", error.message);
}
```

**Common JSON Errors:**
*   Single quotes (`'name'`) → invalid.
*   Trailing comma (`{"a":1,}`) → invalid.
*   Unquoted keys (`{name:"John"}`) → invalid.
*   Comments (`// comment`) → invalid.

### 12.3 AJAX (Asynchronous JavaScript and XML)

**Definition:** AJAX = Web pages ko asynchronously update karna (bina page reload ke).

*   **XMLHttpRequest (XHR):** Old way (vanilla JS).
*   **Fetch API:** Modern way (Promises-based).

**Example (Fetch):**
```javascript
fetch('https://api.example.com/data')
    .then(response => response.json())  // JSON parse
    .then(data => console.log(data))
    .catch(error => console.error(error));
```

**AJAX Process:**
1.  Browser request bhejta hai (XHR/Fetch).
2.  Server JSON response deta hai.
3.  `response.json()` se JSON parse hota hai.
4.  DOM update hota hai (bina reload).

### 12.4 JSONP (JSON with Padding)

**Problem:** Same-origin policy (cross-origin requests blocked).
**Solution:** JSONP — `<script>` tag se JSON data load karna (CORS bypass).

```javascript
// Server response: callback({"name": "John"})
function callback(data) {
    console.log(data.name);  // John
}
// <script src="https://api.example.com/data?callback=callback"></script>
```

**Modern Alternative:** CORS (Cross-Origin Resource Sharing) — server headers se allow karna.

### 12.5 Local Storage (JSON Use Case)

```javascript
// Save object
const user = { name: "John", age: 30 };
localStorage.setItem("user", JSON.stringify(user));

// Retrieve object
const stored = JSON.parse(localStorage.getItem("user"));
console.log(stored.name);  // John
```

*   **localStorage:** Data persists (browser close par bhi).
*   **sessionStorage:** Tab close hone par data lost.

### 12.6 JSON Schema (Extra)

**Definition:** JSON Schema ek vocabulary hai jo JSON data ki structure validate karta hai.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "name": { "type": "string" },
    "age": { "type": "integer", "minimum": 0 }
  },
  "required": ["name", "age"]
}
```

*   **Use:** Data validation (API inputs, config files).
*   **Libraries:** Ajv (JavaScript), jsonschema (Python).

### 12.7 JSON in Different Languages

| Language | Parse | Stringify |
| :--- | :--- | :--- |
| **JavaScript** | `JSON.parse()` | `JSON.stringify()` |
| **Python** | `json.loads()` | `json.dumps()` |
| **Java** | `ObjectMapper.readValue()` | `ObjectMapper.writeValue()` |
| **PHP** | `json_decode()` | `json_encode()` |
| **C#** | `JsonConvert.DeserializeObject()` | `JsonConvert.SerializeObject()` |

---

## 📝 13. Summary, Cheat Sheet & Q&A

### 13.1 Summary
*   **JSON:** Lightweight, human-readable, language-independent data interchange format.
*   **Syntax:** Name/value pairs (double-quoted keys), `{}` for objects, `[]` for arrays.
*   **Data Types:** String, Number, Boolean, Object, Array, Null, Whitespace.
*   **Parsing (`JSON.parse`):** JSON string → JavaScript object. Optional reviver function.
*   **Stringify (`JSON.stringify`):** JavaScript object → JSON string. Optional replacer + space.
*   **Advantages:** Human-readable, lightweight, language-independent, flexible, widely supported.
*   **Disadvantages:** No schema, limited data types, no comments, security concerns (JSON injection).
*   **Extra:** JSON vs XML, JSON vs JS Objects, Deep Clone, AJAX, JSONP, Local Storage, JSON Schema.

### 13.2 Cheat Sheet

```javascript
// JSON Syntax
{
  "key": "value",           // String
  "num": 30,                // Number
  "bool": true,             // Boolean
  "obj": { "a": 1 },        // Object
  "arr": [1, 2, 3],         // Array
  "null": null              // Null
}

// Parse (JSON string → JS object)
const obj = JSON.parse(jsonString);
const obj2 = JSON.parse(jsonString, reviverFn);

// Stringify (JS object → JSON string)
const str = JSON.stringify(obj);
const pretty = JSON.stringify(obj, null, 2);  // 2-space indent
const filtered = JSON.stringify(obj, ["name", "age"]);  // Only keys
const custom = JSON.stringify(obj, replacerFn, 2);  // Custom

// Deep Clone
const clone = JSON.parse(JSON.stringify(original));

// Error Handling
try {
  const data = JSON.parse(str);
} catch (e) {
  console.error("Invalid JSON:", e.message);
}

// Local Storage
localStorage.setItem("key", JSON.stringify(obj));
const saved = JSON.parse(localStorage.getItem("key"));

// Fetch API
fetch('url').then(r => r.json()).then(data => console.log(data));
```

### 13.3 Self-Assessment Questions (PDF Answers)
*Note: PDF mein SAQs ke answers cut hain, par yahan standard answers diye hain.*

1.  **What is JSON?** JavaScript Object Notation — lightweight, human-readable data interchange format.
2.  **Is JSON language-dependent?** No, language-independent (can be used with any programming language).
3.  **What are the 6 JSON data types?** String, Number, Boolean, Object, Array, Null.
4.  **How are keys written in JSON?** Always in double quotes (`"key"`).
5.  **What function parses JSON string to object?** `JSON.parse()`.
6.  **What function converts object to JSON string?** `JSON.stringify()`.
7.  **What is the optional parameter in `JSON.parse()`?** Reviver function (transforms results).
8.  **What is the optional parameter in `JSON.stringify()`?** Replacer (function/array) and space (indentation).
9.  **Can JSON have comments?** No (comments not supported).
10. **What is JSON injection?** Security vulnerability where untrusted JSON data manipulates application.
11. **Difference between JSON and JavaScript object?** JSON keys must be double-quoted; JS object keys can be unquoted. JSON no functions/comments/trailing commas.
12. **JSON vs XML:** JSON lighter, faster, simpler; XML more structured, schema-validated.

### 13.4 Terminal Questions (Hints)
1.  **Explain JSON and its key characteristics.** (Refer Section 2)
2.  **List applications and advantages of JSON.** (Refer Sections 3, 4)
3.  **What are the disadvantages of JSON?** (Refer Section 5)
4.  **Explain JSON syntax with examples.** (Refer Section 6)
5.  **Explain JSON data types with examples.** (Refer Section 7)
6.  **Explain `JSON.parse()` with examples.** (Refer Section 8)
7.  **Explain `JSON.stringify()` with examples.** (Refer Section 9)
8.  **Differentiate JSON and XML.** (Refer Section 10)
9.  **Differentiate JSON and JavaScript object.** (Refer Section 11)

### 13.5 Extra Practice Questions (Exam Special)
1.  What is the difference between JSON and JavaScript object?
2.  How can you clone an object using JSON? What are its limitations?
3.  Explain AJAX and how JSON is used in it.
4.  What is JSONP? Why is it used?
5.  How do you store and retrieve an object in localStorage?
6.  Write an example of `JSON.stringify()` with replacer array.
7.  What happens if you try to parse invalid JSON? How to handle it?
8.  Why does JSON not support comments? (Design decision for simplicity)

---
> **💡 Bhai ka Gyan:** Exam mein **JSON Syntax (3 rules)**, **Data Types (6 types)**, **`JSON.parse()` aur `JSON.stringify()` ke syntax + examples**, aur **JSON vs XML comparison** ke questions pakke aate hain. `JSON.stringify` ke replacer/space parameters aur `JSON.parse` ke reviver function bhi important hain. JSON injection (security) aur no comments (disadvantage) bhi yaad rakhna. Deep clone via JSON ek common exam question hai. All the best! 🚀

# 🍪 Web Programming - Unit 11: Handling Cookies in JavaScript

> **Course:** BCA - Semester 1  
> **Topic:** Cookies, Components, Applications, Advantages/Disadvantages, Creating/Reading/Deleting Cookies, Security 

---

## 📑 Table of Contents
1. [Introduction & Objectives](#-1-introduction--objectives)
2. [What are Cookies?](#-2-what-are-cookies)
3. [Components of a Cookie (7 Parts)](#-3-components-of-a-cookie-7-parts)
4. [Applications of Cookies (5)](#-4-applications-of-cookies-5)
5. [Advantages of Cookies (5)](#-5-advantages-of-cookies-5)
6. [Disadvantages of Cookies (5)](#-6-disadvantages-of-cookies-5)
7. [How Cookies Work (6-Step Flow)](#-7-how-cookies-work-6-step-flow)
8. [Creating Cookies in JavaScript](#-8-creating-cookies-in-javascript)
9. [Reading a Cookie (Missing in PDF, Complete)](#-9-reading-a-cookie-missing-in-pdf-complete)
10. [Setting Expiry Date (Missing in PDF, Complete)](#-10-setting-expiry-date-missing-in-pdf-complete)
11. [Deleting a Cookie (Missing in PDF, Complete)](#-11-deleting-a-cookie-missing-in-pdf-complete)
12. [Cookie Limitations (Missing in PDF, Complete)](#-12-cookie-limitations-missing-in-pdf-complete)
13. [Privacy & Security Concerns (Missing in PDF, Complete)](#-13-privacy--security-concerns-missing-in-pdf-complete)
14. [Extra Exam Topics (First/Third-Party, SameSite, Storage Comparison)](#-14-extra-exam-topics-firstthird-party-samesite-storage-comparison)
15. [Summary, Cheat Sheet & Q&A](#-15-summary-cheat-sheet--qa)

---

## 📌 1. Introduction & Objectives

**Cookie kya hai?** Ek chhota sa data piece jo user ke browser mein store hota hai. Ye web servers user ke device par bhejte hain, aur browser use store karke subsequent requests mein wapas bhejta hai.

**Kyun important hain?**
*   HTTP **stateless** hai (server past requests yaad nahi rakhta).
*   Cookies se **state maintain** hoti hai (sessions, preferences, login state).
*   User experience **personalized** hota hai.

**Learning Objectives (PDF):**
*   Cookies ka purpose aur use cases explain karna.
*   **First-party vs Third-party cookies** ka difference samajhna (privacy implications).
*   JavaScript se cookies read/retrieve karna.
*   Cookie usage ke **ethical considerations** evaluate karna.
*   Comprehensive cookie strategy design karna (user consent, error handling).

---

## 🍪 2. What are Cookies?

**Definition:** Small pieces of data jo web server user ke browser ko bhejta hai, aur browser user ke device par store karta hai.

**Key Points:**
*   HTTP requests ke beech information persistently store karte hain.
*   Use cases: User sessions, personalization, behavior tracking.
*   Examples: User preferences, shopping cart, login sessions.

> [!NOTE]
> **HTTP Stateless hai** — cookies is statelessness ka solution hain (state maintain karne ke liye).

---

## 🧩 3. Components of a Cookie (7 Parts)

| # | Component | Description | Example |
| :--- | :--- | :--- | :--- |
| **1** | **Name** | Cookie ka identifier (unique within domain/path). | `username`, `sessionId` |
| **2** | **Value** | Actual data (string, number, etc.). | `"John"`, `"abc123"` |
| **3** | **Domain** | Kis domain/subdomain ke liye valid hai. | `.example.com` (all subdomains) |
| **4** | **Path** | Server ka path jahan cookie sent hoti hai. | `/account` (only `/account` paths) |
| **5** | **Expiration** | Kab expire hogi (timestamp/Date object). | `Wed, 31 Dec 2025 12:00:00 UTC` |
| **6** | **Secure** | Sirf HTTPS par send hogi (boolean). | `secure` |
| **7** | **HttpOnly** | JavaScript access block (boolean). | `HttpOnly` |

### 3.1 Detailed Explanation

**1. Name:**
*   Cookie ka identifier.
*   Create/read/update/delete ke liye refer karte hain.
*   **Domain + Path ke context mein unique** hona chahiye.

**2. Value:**
*   Actual data (string, number, JSON string).
*   Example: `username=John`.

**3. Domain:**
*   Kis domain ke liye valid.
*   `.example.com` → all subdomains (www, api, etc.).
*   **Not set:** Sirf creating domain ke liye accessible.

**4. Path:**
*   Server path jahan cookie sent hogi.
*   `/account` → only `example.com/account` (not `/profile`).
*   **Not set:** Originating document ke path ke liye valid.

**5. Expiration:**
*   Kab expire hogi (Date object).
*   **Not set:** **Session cookie** → browser close hone par delete.

**6. Secure:**
*   `true` → sirf HTTPS connections par send.
*   Sensitive data (auth tokens, session IDs) ke liye crucial.

**7. HttpOnly:**
*   `true` → sirf HTTP requests se accessible (JavaScript se nahi).
*   **XSS attacks** se protect karta hai (malicious scripts cookie steal nahi kar sakti).

> [!IMPORTANT]
> **Exam Important:** `Secure` (HTTPS only) aur `HttpOnly` (no JS access) dono security flags hain. Sensitive cookies (auth/session) ke liye dono zaroori.

---

## 💡 4. Applications of Cookies (5)

| # | Application | Explanation |
| :--- | :--- | :--- |
| **1** | **Session Management** | Login par session ID cookie mein store. Server user identify karta hai. Session cookies temporary hote hain (browser close/logout par expire). |
| **2** | **Personalization** | User preferences (language, theme, layout) cookies mein store. Return visit par apply hote hain. |
| **3** | **Shopping Carts** | E-commerce mein cart items cookies mein store. Browser close/navigate ke baad bhi persist. |
| **4** | **Tracking User Behavior** | Analytics cookies: pages visited, time spent, actions. Website optimization ke liye insights. |
| **5** | **Authentication** | Login par secure session cookie/token. Subsequent visits mein re-login ki zaroorat nahi. Short lifespan + HttpOnly/Secure flags. |

---

## ✅ 5. Advantages of Cookies (5)

| # | Advantage | Explanation |
| :--- | :--- | :--- |
| **1** | **Persistence** | Expiration date ke saath days/weeks/months tak persist. User sessions, preferences, tracking ke liye valuable. |
| **2** | **Low Overhead** | Lightweight (typically ~4KB per cookie). HTTP requests ka size significantly increase nahi karta. Faster load times. |
| **3** | **Ease of Use** | JavaScript (`document.cookie`) aur server-side languages (PHP, Python, Ruby) mein simple mechanisms. |
| **4** | **Cross-Browser Compatibility** | Chrome, Firefox, Safari, Edge, IE — sab mein supported. Browser-specific issues nahi. |
| **5** | **Scalability** | Small personal sites se large e-commerce platforms tak. Standard part of web development, frameworks/libraries ke saath integrate. |

---

## ⚠️ 6. Disadvantages of Cookies (5)

| # | Disadvantage | Explanation |
| :--- | :--- | :--- |
| **1** | **Privacy Concerns** | User behavior tracking (first-party + third-party cookies). **GDPR** (Europe) aur **CCPA** (California) regulations — user consent required. |
| **2** | **Security Risks** | **XSS** (malicious scripts cookie steal), **CSRF** (attacker tricks user into actions using session cookies). Mitigation: input sanitization, HttpOnly + Secure flags, proper auth. |
| **3** | **Limited Storage** | ~4KB per cookie limit. Large datasets ke liye Web Storage (localStorage/sessionStorage) ya IndexedDB use karo. |
| **4** | **User Control** | Privacy-conscious users cookies disable/delete kar sakte hain. Websites gracefully handle karni chahiye (cookie-less fallback). |
| **5** | **Complexity for Developers** | Large-scale apps mein cookie management complex. Security + compliance (consent mechanisms, data protection, auditing). Backward compatibility + future privacy regulation changes. |

> [!WARNING]
> **Security:** XSS + CSRF cookies ke biggest security risks hain. HttpOnly (XSS protection) + SameSite (CSRF protection) + Secure (HTTPS) flags use karo.

---

## 🔄 7. How Cookies Work (6-Step Flow)

**Cookie Format:** Name-value pair, semi-colons se separated (string form).

### 7.1 Step-by-Step Flow

```
Web Browser → Request → Server
            ← Response + Cookie ←
            → Request + Cookie →
```

| Step | Description |
| :--- | :--- |
| **1. User Sends Request** | User URL enter karta hai ya link click karta hai → browser HTTP request bhejta hai. |
| **2. Server Response** | Server request process karta hai, response generate karta hai (HTML, CSS, JS, etc.). |
| **3. Setting Cookie on Server** | Server response mein `Set-Cookie` header include karta hai (agar data store karna hai). |
| **4. Browser Storage** | Browser `Set-Cookie` header parse karta hai, cookie data locally store karta hai. |
| **5. Subsequent Requests** | Har subsequent request mein browser automatically stored cookies include karta hai (no user action). |
| **6. Server Recognition** | Server cookies read karta hai (session ID, preferences), user identify karta hai, personalized response deta hai. |

### 7.2 `Set-Cookie` Header Format

```http
Set-Cookie: cookieName=cookieValue; expires=expirationTime; path=/; domain=example.com; secure; HttpOnly
```

| Part | Meaning |
| :--- | :--- |
| `cookieName=cookieValue` | Cookie ka name aur value (data). |
| `expires` | Expiration time. Not set → session cookie. |
| `path=/` | Cookie accessible from all parts of website. |
| `domain=.example.com` | Valid for all subdomains. |
| `secure` | Only sent over HTTPS. |
| `HttpOnly` | Not accessible by JavaScript. |

> [!NOTE]
> **PDF Study Note:** Cookie values mein **semicolons, commas, ya whitespace nahi ho sakte**. Isliye `escape()` function se encode karo before storing, aur `unescape()` se decode karo jab read karo.

---

## 🛠️ 8. Creating Cookies in JavaScript

**Method:** `document.cookie` property.

**Basic Syntax:**
```javascript
document.cookie = "name=value";
```

**With Attributes:**
```javascript
document.cookie = "username=John; expires=Wed, 31 Dec 2025 12:00:00 UTC; path=/; domain=.example.com; secure; HttpOnly";
```

### 8.1 PDF Example: WriteCookie Function

```html
<html>
<head>
<script type="text/javascript">
<!--
function WriteCookie() {
    if(document.myform.customer.value == "") {
        alert("Enter some value!");
        return;
    }
    cookievalue = escape(document.myform.customer.value) + ";";
    document.cookie = "name=" + cookievalue;
    document.write("Setting Cookies : " + "name=" + cookievalue);
}
//-->
</script>
</head>
<body>
<form name="myform" action="">
    Enter name: <input type="text" name="customer"/>
    <input type="button" value="Set Cookie" onclick="WriteCookie();"/>
</form>
</body>
</html>
```

**Explanation:**
1.  **HTML Form:** Input field (`customer`) + button (`Set Cookie`).
2.  **`WriteCookie()`:** Button click par call hota hai.
    *   Empty check: Agar input empty → alert.
    *   `escape()` se value encode (special characters ke liye) + semicolon append.
    *   `document.cookie = "name=" + cookievalue` → cookie set.
    *   `document.write()` → confirmation message.

**Output:** Enter name → "Setting Cookies : name=Programming;"

---

## 📖 9. Reading a Cookie (Missing in PDF, Complete)

> [!WARNING]
> PDF page 15 par cut ho gayi thi. Ye section ToC (2.6) mein hai. Ye standard exam content hai.

**Method:** `document.cookie` property (same as creating, par read mode mein).

**Important:** `document.cookie` returns **all cookies** as a single string (semicolon-separated), NOT individual values.

**Example Output:**
```
"name=Programming; username=John; theme=dark"
```

### 9.1 Reading Cookie Values

**Simple Read:**
```javascript
console.log(document.cookie);
// Output: "name=Programming; username=John"
```

**Helper Function (Specific Cookie):**
```javascript
function getCookie(name) {
    let cookies = document.cookie.split(";");
    for(let i = 0; i < cookies.length; i++) {
        let cookie = cookies[i].trim();
        if(cookie.startsWith(name + "=")) {
            return decodeURIComponent(cookie.substring(name.length + 1));
        }
    }
    return null;  // Not found
}

let username = getCookie("username");
console.log(username);  // "John"
```

**Breakdown:**
1.  `document.cookie.split(";")` → saare cookies ka array.
2.  Har cookie ko `trim()` (whitespace remove).
3.  `startsWith(name + "=")` → matching cookie dhundho.
4.  `substring(name.length + 1)` → value extract.
5.  `decodeURIComponent()` → escaped value decode.

### 9.2 Full Example (PDF ToC "Reading a Cookie")

```html
<html>
<head>
<script>
function ReadCookie() {
    if(document.cookie == "") {
        alert("No cookies found!");
        return;
    }
    let cookies = document.cookie.split(";");
    for(let i = 0; i < cookies.length; i++) {
        alert("Cookie: " + cookies[i]);
    }
}
</script>
</head>
<body>
<input type="button" value="Read Cookies" onclick="ReadCookie();"/>
</body>
</html>
```

> [!NOTE]
> **`document.cookie` mein `HttpOnly` cookies visible nahi hote** (by design — JS access block hai).

---

## ⏰ 10. Setting Expiry Date (Missing in PDF, Complete)

> [!WARNING]
> PDF mein ye section cut ho gaya tha (ToC 2.7). Ye standard exam content hai.

**Default:** Agar expiration set nahi hai → **Session Cookie** (browser close hone par delete).

**Permanent/Expiring Cookie:** `expires` attribute with Date object.

### 10.1 Setting Expiry Date

```javascript
// Set cookie with expiry (1 day)
let date = new Date();
date.setTime(date.getTime() + (1 * 24 * 60 * 60 * 1000)); // 1 day
let expires = "expires=" + date.toUTCString();
document.cookie = "username=John; " + expires + "; path=/";
```

**Breakdown:**
*   `new Date()` → current date.
*   `setTime()` + milliseconds → expiry time.
*   `toUTCString()` → required format (UTC string).
*   `document.cookie` → set with `expires` attribute.

### 10.2 Helper Functions

**Set Cookie Function:**
```javascript
function setCookie(name, value, days) {
    let expires = "";
    if(days) {
        let date = new Date();
        date.setTime(date.getTime() + (days * 24 * 60 * 60 * 1000));
        expires = "; expires=" + date.toUTCString();
    }
    document.cookie = name + "=" + (value || "") + expires + "; path=/";
}

setCookie("username", "John", 30);  // 30 days expiry
setCookie("theme", "dark");         // Session cookie
```

**Get Cookie Function:**
```javascript
function getCookie(name) {
    let nameEQ = name + "=";
    let ca = document.cookie.split(';');
    for(let i = 0; i < ca.length; i++) {
        let c = ca[i];
        while(c.charAt(0) == ' ') c = c.substring(1, c.length);
        if(c.indexOf(nameEQ) == 0) return c.substring(nameEQ.length, c.length);
    }
    return null;
}
```

---

## 🗑️ 11. Deleting a Cookie (Missing in PDF, Complete)

> [!WARNING]
> PDF mein ye section cut ho gaya tha (ToC 2.8). Ye standard exam content hai.

**Method:** Cookie ko delete karne ke liye uski **expiry date ko past** mein set karo.

### 11.1 Delete Cookie

```javascript
function deleteCookie(name) {
    document.cookie = name + "=; expires=Thu, 01 Jan 1970 00:00:00 UTC; path=/;";
}
```

**Explanation:**
*   `name + "="` → empty value.
*   `expires=Thu, 01 Jan 1970...` → past date (immediately expire).
*   `path=/` → same path as original cookie (important!).

**Why "past date" works?** Browser cookie check karta hai — agar expiry date past mein hai, toh cookie automatically delete ho jati hai.

> [!TIP]
> **Path Important:** Delete karte waqt same `path` aur `domain` use karo jo create karte waqt tha. Warna cookie delete nahi hogi.

---

## ⚠️ 12. Cookie Limitations (Missing in PDF, Complete)

> [!WARNING]
> PDF mein ye section cut ho gaya tha (ToC 2.9). Ye standard exam content hai.

### 12.1 Size Limit
*   **~4KB per cookie** (name + value + attributes).
*   Large data ke liye Web Storage use karo.

### 12.2 Number of Cookies
*   Typically **20 cookies per domain** (browser-dependent).
*   **4-50 cookies per path** (varies).
*   Exceeding limit → oldest cookies deleted.

### 12.3 Data Type Limitation
*   Cookies sirf **strings** store karte hain.
*   Numbers, objects, arrays → stringify karke store karo.

```javascript
// Object store
let user = {name: "John", age: 30};
document.cookie = "user=" + JSON.stringify(user);

// Retrieve
let userStr = getCookie("user");
let userObj = JSON.parse(userStr);
```

### 12.4 Network Overhead
*   Har request mein cookies include hoti hain → unnecessary data transfer.
*   Large number of cookies → slower requests.

### 12.5 Domain/Path Restrictions
*   Cookies cross-domain share nahi hoti.
*   Third-party cookies restricted by modern browsers.

### 12.6 Security Restrictions
*   `Secure` (HTTPS only), `HttpOnly` (no JS access).
*   SameSite attribute (CSRF protection).

---

## 🔒 13. Privacy & Security Concerns (Missing in PDF, Complete)

> [!WARNING]
> PDF mein ye section cut ho gaya tha (ToC 2.10). Ye standard exam content hai.

### 13.1 Privacy Concerns

**Tracking:** Cookies user behavior track karti hain (pages, clicks, time spent).

**Regulations:**
*   **GDPR (Europe):** User consent required for non-essential cookies.
*   **CCPA (California):** User right to know/opt-out.
*   **Cookie Consent Banners:** Websites ko consent lena padta hai.

**First-party vs Third-party:**
*   **First-party cookies:** Website sets karta hai (trusted).
*   **Third-party cookies:** Advertisers/analytics providers set karte hain (cross-site tracking).

### 13.2 Security Risks

| Risk | Description | Mitigation |
| :--- | :--- | :--- |
| **XSS (Cross-Site Scripting)** | Malicious script cookie steal karta hai. | `HttpOnly` flag, input sanitization |
| **CSRF (Cross-Site Request Forgery)** | Attacker session cookie use karke unauthorized actions. | `SameSite` attribute, CSRF tokens |
| **Session Hijacking** | Attacker session cookie steal karke impersonate. | `Secure` flag, short expiry, regenerate tokens |
| **Cookie Tossing** | Malicious subdomain cookie overwrite. | Domain restriction, prefix (`__Host-`, `__Secure-`) |

### 13.3 Security Flags

| Flag | Purpose |
| :--- | :--- |
| **Secure** | HTTPS only transmission. |
| **HttpOnly** | No JavaScript access (XSS protection). |
| **SameSite=Strict** | Cross-site requests mein send nahi. |
| **SameSite=Lax** | Top-level navigation mein send. |
| **SameSite=None** | Cross-site send (Secure required). |

### 13.4 Best Practices

1.  Sensitive data (passwords) cookies mein **kabhi store na karo**.
2.  `HttpOnly` + `Secure` flags **always** for auth cookies.
3.  `SameSite` attribute use karo (CSRF protection).
4.  Short expiry for session cookies.
5.  Regular cookie audit.
6.  User consent mechanism (GDPR compliance).
7.  Data encryption (sensitive data ke liye).

---

## 🌐 14. Extra Exam Topics (First/Third-Party, SameSite, Storage Comparison)

> [!IMPORTANT]
> Ye topics PDF mein nahi hain, par exams mein pakke aate hain.

### 14.1 First-Party vs Third-Party Cookies

| Feature | First-Party Cookies | Third-Party Cookies |
| :--- | :--- | :--- |
| **Setter** | Website (visited domain) | External domain (advertisers, analytics) |
| **Domain** | `example.com` | `ads.com`, `analytics.com` |
| **Use** | Sessions, preferences, personalization | Cross-site tracking, targeted ads |
| **Privacy** | Generally trusted | Privacy concerns (tracking) |
| **Browser Support** | Widely supported | Being phased out (Chrome, Safari) |

### 14.2 SameSite Attribute (CSRF Protection)

| Value | Behavior |
| :--- | :--- |
| **Strict** | Only same-site requests mein send. (Most secure) |
| **Lax** | Top-level GET navigation mein send (default in modern browsers). |
| **None** | Cross-site send (Secure flag required). |

```javascript
document.cookie = "session=abc123; SameSite=Strict; Secure";
```

### 14.3 Cookies vs LocalStorage vs SessionStorage

| Feature | Cookies | LocalStorage | SessionStorage |
| :--- | :--- | :--- | :--- |
| **Capacity** | ~4KB | ~5-10MB | ~5-10MB |
| **Expiry** | Manual (expires) | Never (until deleted) | Tab close |
| **Sent to Server** | Automatically (every request) | No | No |
| **JavaScript Access** | Yes (unless HttpOnly) | Yes | Yes |
| **Scope** | Domain + Path | Origin | Origin + Tab |
| **Security** | HttpOnly/Secure/SameSite | Client-side only | Client-side only |
| **Use Case** | Sessions, auth | Large data, offline | Temporary data |

### 14.4 JSON in Cookies

Cookies sirf strings store karte hain. Complex data ke liye JSON.stringify/JSON.parse use karo.

```javascript
// Store object
let preferences = {theme: "dark", lang: "en"};
document.cookie = "prefs=" + JSON.stringify(preferences) + "; path=/";

// Retrieve
let prefsStr = getCookie("prefs");
let prefs = JSON.parse(prefsStr);
console.log(prefs.theme);  // "dark"
```

### 14.5 Cookie Prefixes (Security)

| Prefix | Requirement |
| :--- | :--- |
| **`__Secure-`** | Must have `Secure` flag, HTTPS origin |
| **`__Host-`** | Must have `Secure`, `Path=/`, no `Domain` attribute |

```javascript
document.cookie = "__Host-session=abc; Secure; Path=/";
```

### 14.6 Cookie Consent (GDPR)

```javascript
// Check if consent given
if(!getCookie("cookieConsent")) {
    showConsentBanner();
}

// On consent
setCookie("cookieConsent", "accepted", 365);
```

---

## 📝 15. Summary, Cheat Sheet & Q&A

### 15.1 Summary
*   **Cookies:** Small data pieces stored on user's browser.
*   **Components:** Name, Value, Domain, Path, Expiration, Secure, HttpOnly.
*   **Applications:** Session management, personalization, shopping cart, tracking, authentication.
*   **Advantages:** Persistence, low overhead, ease of use, cross-browser, scalability.
*   **Disadvantages:** Privacy concerns, security risks, limited storage, user control, complexity.
*   **Working:** Request → Set-Cookie → Browser stores → Subsequent requests include cookie.
*   **Creating:** `document.cookie = "name=value; attributes"`.
*   **Reading:** `document.cookie` (all cookies string), helper functions.
*   **Expiry:** `expires=Date;` (default: session cookie).
*   **Deleting:** Set expiry to past date.
*   **Limitations:** ~4KB, 20 cookies/domain, strings only.
*   **Security:** XSS (HttpOnly), CSRF (SameSite), Session Hijacking (Secure).

### 15.2 Cheat Sheet

```javascript
// Create Cookie
document.cookie = "name=value; expires=date; path=/; domain=.example.com; secure; HttpOnly";

// Read Cookies (all)
console.log(document.cookie);

// Read Specific Cookie
function getCookie(name) {
    let cookies = document.cookie.split("; ");
    for(let c of cookies) {
        let [n, v] = c.split("=");
        if(n === name) return decodeURIComponent(v);
    }
    return null;
}

// Set with Expiry (1 day)
let d = new Date();
d.setTime(d.getTime() + 86400000);
document.cookie = "username=John; expires=" + d.toUTCString() + "; path=/";

// Delete Cookie
document.cookie = "username=; expires=Thu, 01 Jan 1970 00:00:00 UTC; path=/;";

// Security Flags
document.cookie = "session=abc; Secure; HttpOnly; SameSite=Strict;";

// JSON in Cookie
document.cookie = "user=" + JSON.stringify({name: "John"});
let user = JSON.parse(getCookie("user"));

// Session vs Persistent
document.cookie = "theme=dark;";                    // Session
document.cookie = "theme=dark; expires=...;";       // Persistent
```

### 15.3 Self-Assessment Questions (PDF Answers - jahan tak available hain)
*Note: PDF mein SAQs ke answers cut hain, par yahan standard answers diye hain.*

1.  **What are cookies?** Small data pieces stored on user's browser.
2.  **Why are cookies used?** State management, personalization, sessions, tracking.
3.  **What are the 7 components of a cookie?** Name, Value, Domain, Path, Expiration, Secure, HttpOnly.
4.  **Which attribute restricts JS access?** `HttpOnly`.
5.  **Which attribute sends cookie over HTTPS only?** `Secure`.
6.  **What is a session cookie?** Cookie without expiry (deleted on browser close).
7.  **How to read all cookies?** `document.cookie`.
8.  **How to delete a cookie?** Set expiry to past date.
9.  **What is the size limit of a cookie?** ~4KB.
10. **How to prevent XSS in cookies?** `HttpOnly` flag.
11. **How to prevent CSRF?** `SameSite` attribute, CSRF tokens.
12. **What is GDPR?** European privacy regulation requiring consent for cookies.
13. **First-party vs third-party cookies?** First-party: visited domain sets; Third-party: external domain sets.
14. **How to store objects in cookies?** `JSON.stringify()` → store → `JSON.parse()` → retrieve.
15. **What is SameSite attribute?** CSRF protection; controls cross-site sending.

### 15.4 Terminal Questions (Hints)
1.  **What are cookies? Explain their purpose.** (Refer Section 2)
2.  **Explain the components of a cookie.** (Refer Section 3)
3.  **What are the applications of cookies?** (Refer Section 4)
4.  **Explain advantages and disadvantages of cookies.** (Refer Sections 5, 6)
5.  **How do cookies work? Explain the flow.** (Refer Section 7)
6.  **How to create and read cookies in JavaScript?** (Refer Sections 8, 9)
7.  **How to set expiry date and delete cookies?** (Refer Sections 10, 11)
8.  **What are the limitations of cookies?** (Refer Section 12)
9.  **Explain privacy and security concerns related to cookies.** (Refer Section 13)
10. **What are first-party and third-party cookies?** (Refer Section 14.1)
11. **Differentiate cookies, localStorage, and sessionStorage.** (Refer Section 14.3)
12. **How can cookies be made secure?** (Refer Section 13.3)

### 15.5 Extra Practice Questions (Exam Special)
1.  Write a JavaScript function to set a cookie that expires in 7 days.
2.  Write a function to delete a specific cookie.
3.  How do you store a JSON object in a cookie?
4.  What is the difference between session cookie and persistent cookie?
5.  Explain `SameSite` attribute values (Strict, Lax, None).
6.  How does `HttpOnly` prevent XSS attacks?
7.  What is CSRF? How do cookies relate to it?
8.  Explain the `escape()` and `unescape()` functions in cookie context.
9.  Why can't `document.cookie` access HttpOnly cookies?
10. What are cookie prefixes (`__Host-`, `__Secure-`)?
11. Explain the role of cookies in session management.
12. How would you implement a cookie consent banner?

---
> **💡 Bhai ka Gyan:** Exam mein **Cookie Components (Name, Value, Domain, Path, Expires, Secure, HttpOnly)**, **Applications (Session, Personalization, Cart, Tracking, Auth)**, **Creating/Reading/Deleting Cookies**, aur **Security (XSS, CSRF, HttpOnly, Secure, SameSite)** ke questions pakke aate hain. `document.cookie` syntax aur `escape()`/`unescape()` ka use yaad rakhna. First-party vs Third-party cookies aur GDPR/CCPA ka concept bhi important hai. Cookies vs localStorage vs sessionStorage ka comparison table extra practice kar lena. All the best! 🚀

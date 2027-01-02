# 🌐 Web Programming - Unit 10: Advanced JavaScript

> **Course:** BCA - Semester 1  
> **Topic:** HTTP Protocol, Request-Response Cycle, HTTP Methods (GET, POST, PUT, DELETE), Status Codes

---

## 📑 Table of Contents
1. [Introduction & Objectives](#-1-introduction--objectives)
2. [What is HTTP? (Basics)](#-2-what-is-http-basics)
3. [HTTP Request-Response Cycle](#-3-http-request-response-cycle)
4. [URL Structure (Exam Important)](#-4-url-structure-exam-important)
5. [Applications of HTTP](#-5-applications-of-http)
6. [History of HTTP](#-6-history-of-http)
7. [Advantages of HTTP](#-7-advantages-of-http)
8. [Disadvantages of HTTP](#-8-disadvantages-of-http)
9. [HTTP Methods (Complete)](#-9-http-methods-complete)
10. [HTTP Status Codes (Missing in PDF, Complete)](#-10-http-status-codes-missing-in-pdf-complete)
11. [Extra Exam Topics (HTTPS, Cookies, CORS, REST, WebSockets)](#-11-extra-exam-topics-https-cookies-cors-rest-websockets)
12. [Summary, Cheat Sheet & Q&A](#-12-summary-cheat-sheet--qa)

---

## 📌 1. Introduction & Objectives

**HTTP (Hypertext Transfer Protocol)** World Wide Web par communication ka **backbone** hai. Ye **client (browser) aur server** ke beech information exchange karta hai.

*   **Application-layer protocol:** Ye rules define karta hai ki hypertext documents (text with links) kaise request aur transmit honge.
*   **Client-Server Model:** Web browsers (clients) resources request karte hain, web servers response dete hain.

**Learning Objectives:**
*   HTTP request aur response ke core components describe karna.
*   HTTP methods (GET, POST, PUT, DELETE) differentiate karna.
*   HTTP requests construct karna (methods, headers, URL parameters).
*   HTTP methods ke advantages/limitations evaluate karna (idempotence, safety, data transfer).
*   HTTP-based solutions design karna (methods + status codes).

---

## 📡 2. What is HTTP? (Basics)

**Full Form:** Hypertext Transfer Protocol

**Key Characteristics:**

| # | Characteristic | Explanation |
| :--- | :--- | :--- |
| **1** | **Stateless Protocol** | Har interaction independent hai. Server past requests ki information retain nahi karta. Har request mein saari necessary information honi chahiye. |
| **2** | **Application-Layer** | Network stack ke application layer par kaam karta hai (TCP/IP ke upar). |
| **3** | **Client-Server Model** | Client request bhejta hai, server response deta hai. |
| **4** | **Plain Text** | Requests/responses human-readable text format mein hote hain. |

> [!IMPORTANT]
> **Statelessness ka matlab:** Server ko yaad nahi rehta ki tum kaun ho, kya pehle kiya tha. Har request fresh hai. Isliye cookies/sessions use karte hain (state maintain karne ke liye).

---

## 🔄 3. HTTP Request-Response Cycle

HTTP ka core interaction **request-response cycle** hai:

### 3.1 HTTP Request (Client → Server)

**Request Structure:**
```
Request Line | Headers | Blank Line | Body (optional)
```

| Part | Description | Example |
| :--- | :--- | :--- |
| **Request Line** | Method + URL + HTTP version | `GET /hello.htm HTTP/1.1` |
| **Headers** | Additional info (key-value pairs) | `Host: www.example.com`, `User-Agent: Mozilla/5.0` |
| **Blank Line** | Separator (empty line) | — |
| **Body** | Data (optional, mainly POST/PUT) | `{"name": "John"}` |

**Request Line Components:**
*   **Method:** GET, POST, PUT, DELETE, etc.
*   **URL:** Resource ka path (`/hello.htm`)
*   **HTTP Version:** `HTTP/1.1`

### 3.2 Web Server Processing

Server request receive karta hai aur method + URL ke basis par process karta hai:
*   Database se data retrieve karna
*   Dynamic content generate karna
*   Files fetch karna

### 3.3 HTTP Response (Server → Client)

**Response Structure:**
```
Status Line | Headers | Blank Line | Body (optional)
```

| Part | Description | Example |
| :--- | :--- | :--- |
| **Status Line** | HTTP version + Status Code + Reason | `HTTP/1.1 200 OK` |
| **Headers** | Metadata (key-value pairs) | `Content-Type: text/html`, `Content-Length: 88` |
| **Blank Line** | Separator | — |
| **Body** | Actual content (HTML, JSON, etc.) | `<html>...</html>` |

**Status Code:** Outcome batata hai (200 = Success, 404 = Not Found, 500 = Server Error).

### 3.4 Client Processing

Client (browser) response receive karta hai:
*   Response parse karta hai
*   Content extract karta hai
*   HTML ko render karta hai (web page display)

**Full Cycle:**
```
Client (Browser) → HTTP Request → Server
                    ↓
Client (Browser) ← HTTP Response ← Server
                    ↓
              Render/Display
```

---

## 🔗 4. URL Structure (Exam Important)

**URL = Uniform Resource Locator** — Resource ka address.

**Basic Structure:**
```
method://host:port/path
```

| Component | Description | Example |
| :--- | :--- | :--- |
| **Method (Scheme)** | Protocol | `http://`, `https://` |
| **Host** | Server ka domain/IP | `www.example.com` |
| **Port** | Server port (default: 80 for HTTP, 443 for HTTPS) | `:8080` |
| **Path** | Resource ka path | `/hello.htm`, `/api/users` |

**Full URL Example:**
```
https://www.example.com:443/api/users?id=10&name=John
│       │               │    │         │
│       │               │    │         └── Query Parameters
│       │               │    └── Path
│       │               └── Port (optional)
│       └── Host
└── Scheme (Protocol)
```

**Query Parameters:** `?key1=value1&key2=value2` — GET requests mein data bhejne ke liye.

---

## 🌍 5. Applications of HTTP

### 5.1 Web Browsing
*   URL type karte hi browser HTTP request bhejta hai.
*   Server response mein HTML, CSS, JS, images, etc. aate hain.
*   Browser parse karke page render karta hai.

### 5.2 Web Services
*   Software systems internet par communicate karte hain.
*   HTTP request → Web service processing → HTTP response (JSON/XML).
*   Examples: Database access, weather data, payment gateways, social media APIs.

### 5.3 APIs (Application Programming Interfaces)
*   API provider HTTP endpoints expose karta hai.
*   Clients (web apps, mobile apps) HTTP requests bhejte hain.
*   Server JSON/XML response return karta hai.
*   Modern software development mein extensive use.

> [!NOTE]
> **PDF ke according:** HTTP web browsing, web services, aur APIs teeno ke liye foundational hai. Ye data exchange aur client-server interactions ko seamless banata hai.

---

## 📜 6. History of HTTP

**Inventor:** Tim Berners-Lee (CERN)

| Version | Year | Details |
| :--- | :--- | :--- |
| **HTTP/0.9** | 1991 | First version. Basic GET only. |
| **HTTP/1.0** | 1996 | RFC 1945. Headers, status codes added. |
| **HTTP/1.1** | 1997 | RFC 2068 (Jan 1997), RFC 2616 (Jun 1999). Persistent connections, pipelining. |
| **HTTP/2.0** | 2015 | RFC 7540 (May 14, 2015). Multiplexing, header compression, server push. |
| **HTTP/3.0** | 2020s | Based on QUIC (Google's transport protocol). Faster, UDP-based. |

**HTTP/3.0:** Hyper-Text Transfer Protocol QUIC — transport layer network protocol (Google developed).

---

## ✅ 7. Advantages of HTTP

| # | Advantage | Explanation |
| :--- | :--- | :--- |
| **1** | **Simple & Human-Readable** | Plain text requests/responses. Easy debugging, troubleshooting, documentation, learning. Tools like Postman, browser dev tools se inspect karna aasan. |
| **2** | **Platform-Independent** | Any OS, language, technology ke saath kaam karta hai. Cross-compatibility, choice of dev tools, scalability. |
| **3** | **Extensible** | Custom headers, custom HTTP methods. RESTful APIs design karna possible. Adaptable to various use cases. |

---

## ⚠️ 8. Disadvantages of HTTP

| # | Disadvantage | Explanation |
| :--- | :--- | :--- |
| **1** | **Statelessness** | Session management nahi hai. Cookies/server-side sessions implement karna padta hai. Inefficient context handling (server previous interactions nahi yaad rakhta). |
| **2** | **Security** | No default encryption. Data exposure (plaintext), MITM attacks, data integrity issues. **Solution: HTTPS** (TLS encryption). |
| **3** | **Performance** | Connection overhead (new connection per request). Lack of persistent connections (traditional). High header overhead. Real-time apps ke liye WebSockets better. |

> [!WARNING]
> **Security:** HTTP plain text hai. HTTPS (HTTP Secure) TLS protocol se data encrypt karta hai. Modern websites ke liye HTTPS standard hai.

---

## 🛠️ 9. HTTP Methods (Complete)

HTTP methods (request methods) define karte hain ki client resource par **kya action** perform karna chahta hai. Method names **case-sensitive** hain aur **UPPERCASE** mein use hote hain.

### 9.1 GET

*   **Purpose:** Resource se data request karna. No side effects, no modification.
*   **Usage:** Web pages, images, stylesheets fetch karna. Data URL mein query parameters ke roop mein append hota hai.
*   **Idempotent:** Yes (same request same result).
*   **Safe:** Yes (no data modification).
*   **Body:** No.

**Example:**
```http
GET /hello.htm HTTP/1.1
User-Agent: Mozilla/4.0 (compatible; MSIE5.01; Windows NT)
Host: www.example.com
Accept-Language: en-us
Accept-Encoding: gzip, deflate
Connection: Keep-Alive
```

**Response:**
```http
HTTP/1.1 200 OK
Date: Mon, 27 Jul 2009 12:28:53 GMT
Server: Apache/2.2.14 (Win32)
Last-Modified: Wed, 22 Jul 2009 19:15:56 GMT
ETag: "34aa387-d-1568eb00"
Vary: Authorization,Accept
Accept-Ranges: bytes
Content-Length: 88
Content-Type: text/html
Connection: Closed

<html>
<body>
<h1>Hello, World!</h1>
</body>
</html>
```

### 9.2 POST

*   **Purpose:** Data submit karna (new resource create, existing update, or server-side actions).
*   **Usage:** Forms submit karna, files upload karna, complex requests.
*   **Idempotent:** No (same request different results possible).
*   **Safe:** No.
*   **Body:** Yes (data request body mein).

**Example:**
```http
POST /cgi-bin/process.cgi HTTP/1.1
User-Agent: Mozilla/4.0 (compatible; MSIE5.01; Windows NT)
Host: www.example.com
Content-Type: text/xml; charset=utf-8
Content-Length: 88
Accept-Language: en-us
Accept-Encoding: gzip, deflate
Connection: Keep-Alive

<?xml version="1.0" encoding="utf-8"?>
<string xmlns="http://clearforest.com/">string</string>
```

**Response:**
```http
HTTP/1.1 200 OK
Date: Mon, 27 Jul 2009 12:28:53 GMT
Server: Apache/2.2.14 (Win32)
...
<html>
<body>
<h1>Request Processed Successfully</h1>
</body>
</html>
```

### 9.3 PUT

*   **Purpose:** Specified resource update karna, ya naya resource create karna (agar exist nahi karta).
*   **Usage:** Data update karna (web page content modify, resource replace).
*   **Idempotent:** Yes (same request same result).
*   **Safe:** No.
*   **Body:** Yes.

**Example:**
```http
PUT /hello.htm HTTP/1.1
User-Agent: Mozilla/4.0 (compatible; MSIE5.01; Windows NT)
Host: www.example.com
Accept-Language: en-us
Connection: Keep-Alive
Content-type: text/html
Content-Length: 182

<html>
<body>
<h1>Hello, World!</h1>
</body>
</html>
```

**Response:**
```http
HTTP/1.1 201 Created
Date: Mon, 27 Jul 2009 12:28:53 GMT
Server: Apache/2.2.14 (Win32)
Content-type: text/html
Content-length: 30
Connection: Closed

<html>
<body>
<h1>The file was created.</h1>
</body>
</html>
```

### 9.4 DELETE

*   **Purpose:** Specified resource remove karna.
*   **Usage:** File delete karna, database record remove karna.
*   **Idempotent:** Yes.
*   **Safe:** No.
*   **Body:** No (usually).

**Example (PDF cut tha, complete kiya):**
```http
DELETE /hello.htm HTTP/1.1
User-Agent: Mozilla/4.0 (compatible; MSIE5.01; Windows NT)
Host: www.example.com
Accept-Language: en-us
Connection: Keep-Alive
```

**Response:**
```http
HTTP/1.1 200 OK
Date: Mon, 27 Jul 2009 12:28:53 GMT
Server: Apache/2.2.14 (Win32)
Content-type: text/html
Content-length: 30
Connection: Closed

<html>
<body>
<h1>URL deleted.</h1>
</body>
</html>
```

### 9.5 Extra Methods (PDF mein nahi hain, par exam important)

| Method | Purpose | Idempotent | Safe | Body |
| :--- | :--- | :--- | :--- | :--- |
| **PATCH** | Partial resource update | No | No | Yes |
| **HEAD** | GET jaisa, par response body nahi (headers only) | Yes | Yes | No |
| **OPTIONS** | Supported methods/communication options discover karna | Yes | Yes | No |
| **TRACE** | Request ko echo karna (debugging) | Yes | Yes | No |
| **CONNECT** | Proxy tunnel establish karna | No | No | No |

### 9.6 HTTP Methods Comparison Table (Exam Important)

| Feature | GET | POST | PUT | DELETE | PATCH |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Purpose** | Retrieve | Submit | Update/Create | Remove | Partial Update |
| **Idempotent** | Yes | No | Yes | Yes | No |
| **Safe** | Yes | No | No | No | No |
| **Body** | No | Yes | Yes | No | Yes |
| **Cacheable** | Yes | No (usually) | No | No | No |
| **Data Location** | URL params | Request body | Request body | URL | Request body |

> [!IMPORTANT]
> **Idempotent kya hai?** Same request multiple times bhejne se same result aata hai. GET/PUT/DELETE idempotent hain. POST idempotent nahi (multiple submissions = multiple resources).
>
> **Safe kya hai?** Request se server state change nahi hoti. GET/HEAD/OPTIONS safe hain.

---

## 📊 10. HTTP Status Codes (Missing in PDF, Complete)

> [!WARNING]
> PDF page 16 par cut ho gayi thi. Status Codes ka section ToC (pages 21-26) mein hai par content missing hai. Ye standard exam content hai.

**Status Code kya hai?** 3-digit number jo server ke response ka outcome batata hai.

### 10.1 Status Code Classes (5 Categories)

| Class | Range | Meaning | Example |
| :--- | :--- | :--- | :--- |
| **1xx** | 100-199 | Informational (Request received, continuing) | 100 Continue, 101 Switching Protocols |
| **2xx** | 200-299 | Success (Request successfully processed) | 200 OK, 201 Created, 204 No Content |
| **3xx** | 300-399 | Redirection (Further action needed) | 301 Moved Permanently, 302 Found, 304 Not Modified |
| **4xx** | 400-499 | Client Error (Bad request, not found, unauthorized) | 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found |
| **5xx** | 500-599 | Server Error (Server failed to fulfill request) | 500 Internal Server Error, 502 Bad Gateway, 503 Service Unavailable |

### 10.2 Common Status Codes (Detailed)

#### 1xx - Informational
| Code | Name | Meaning |
| :--- | :--- | :--- |
| **100** | Continue | Client continue kar sakta hai. |
| **101** | Switching Protocols | Server protocol switch kar raha hai (e.g., WebSocket upgrade). |

#### 2xx - Success
| Code | Name | Meaning |
| :--- | :--- | :--- |
| **200** | OK | Request successful. Response mein content hai. |
| **201** | Created | New resource successfully create hua (PUT/POST ke baad). |
| **202** | Accepted | Request accept hua, processing pending. |
| **204** | No Content | Request successful, par response body empty. |

#### 3xx - Redirection
| Code | Name | Meaning |
| :--- | :--- | :--- |
| **301** | Moved Permanently | Resource permanently new URL par move ho gaya. |
| **302** | Found (Temporary Redirect) | Resource temporarily new URL par hai. |
| **304** | Not Modified | Resource change nahi hua (caching ke liye). |
| **307** | Temporary Redirect | Same as 302, par method change nahi hota. |

#### 4xx - Client Error
| Code | Name | Meaning |
| :--- | :--- | :--- |
| **400** | Bad Request | Request syntax invalid ya malformed. |
| **401** | Unauthorized | Authentication required (login karo). |
| **403** | Forbidden | Authentication hai par access denied. |
| **404** | Not Found | Resource exist nahi karta. |
| **405** | Method Not Allowed | Method supported nahi (e.g., DELETE on read-only resource). |
| **408** | Request Timeout | Client ne request time par complete nahi ki. |
| **429** | Too Many Requests | Rate limit exceeded (too many requests). |

#### 5xx - Server Error
| Code | Name | Meaning |
| :--- | :--- | :--- |
| **500** | Internal Server Error | Server mein unexpected error. |
| **501** | Not Implemented | Server method support nahi karta. |
| **502** | Bad Gateway | Invalid response from upstream server. |
| **503** | Service Unavailable | Server temporarily unavailable (overload/maintenance). |
| **504** | Gateway Timeout | Upstream server se response time out. |

> [!TIP]
> **Exam Trick:** Status code ka pehla digit category batata hai: 2 = Success, 3 = Redirect, 4 = Client Error, 5 = Server Error.

---

## 🧠 11. Extra Exam Topics (HTTPS, Cookies, CORS, REST, WebSockets)

> [!IMPORTANT]
> Ye topics PDF mein nahi hain, par exams mein pakke aate hain.

### 11.1 HTTP vs HTTPS

| Feature | HTTP | HTTPS |
| :--- | :--- | :--- |
| **Full Form** | Hypertext Transfer Protocol | HTTP Secure |
| **Encryption** | None (plain text) | TLS/SSL encryption |
| **Port** | 80 | 443 |
| **Security** | Vulnerable (MITM, eavesdropping) | Secure |
| **URL Prefix** | `http://` | `https://` |
| **Use Case** | Legacy, internal | Modern web (standard) |

### 11.2 Cookies & Sessions (Statelessness Solution)

**Cookies:** Small data pieces jo browser mein store hote hain.
*   Server `Set-Cookie` header se cookie set karta hai.
*   Browser har request mein `Cookie` header se cookie bhejta hai.
*   Use: Session ID, user preferences, tracking.

**Sessions:** Server-side state storage.
*   Session ID cookie mein store hota hai.
*   Server session ID se user data retrieve karta hai.
*   Use: Login state, shopping cart.

```http
Set-Cookie: sessionId=abc123; HttpOnly; Secure
Cookie: sessionId=abc123
```

### 11.3 CORS (Cross-Origin Resource Sharing)

**Problem:** Same-Origin Policy — browser different origin (domain/port/protocol) se requests block karta hai.

**Solution:** CORS headers server se allow karna.

```http
Access-Control-Allow-Origin: https://example.com
Access-Control-Allow-Methods: GET, POST, PUT
Access-Control-Allow-Headers: Content-Type
```

### 11.4 REST API Basics

**REST (Representational State Transfer):** Architectural style for APIs.

**RESTful API Principles:**
1.  **Client-Server:** Separation of concerns.
2.  **Stateless:** Each request contains all info.
3.  **Cacheable:** Responses cacheable.
4.  **Uniform Interface:** Standard methods (GET, POST, PUT, DELETE).
5.  **Layered System:** Intermediate servers allowed.

**REST Endpoints Example:**
```
GET    /api/users        → Get all users
GET    /api/users/1      → Get user 1
POST   /api/users        → Create new user
PUT    /api/users/1      → Update user 1
DELETE /api/users/1      → Delete user 1
```

### 11.5 WebSockets

**Problem:** HTTP unidirectional (client requests, server responds). Real-time bidirectional communication ke liye inefficient.

**Solution:** WebSockets — full-duplex communication over single TCP connection.

```javascript
const ws = new WebSocket('ws://example.com/socket');
ws.onmessage = (event) => console.log(event.data);
ws.send('Hello Server!');
```

**Use Cases:** Chat apps, live notifications, gaming, stock tickers.

### 11.6 AJAX (Asynchronous JavaScript and XML)

**Concept:** Page reload ke bina server se data fetch karna.

**Technologies:**
*   **XMLHttpRequest (XHR):** Old way.
*   **Fetch API:** Modern way (Promises).

```javascript
// Fetch API
fetch('https://api.example.com/data')
    .then(response => response.json())
    .then(data => console.log(data))
    .catch(error => console.error(error));
```

### 11.7 HTTP Caching

**Cache Headers:**
*   `Cache-Control: max-age=3600` (1 hour cache)
*   `ETag: "abc123"` (resource version)
*   `Last-Modified: Wed, 22 Jul 2009 19:15:56 GMT`

**Cache Behavior:**
*   Browser cached resource ko reuse karta hai (faster).
*   `304 Not Modified` response se validation hoti hai.

### 11.8 HTTP Headers (Common)

| Header | Purpose | Example |
| :--- | :--- | :--- |
| **Host** | Target server | `Host: www.example.com` |
| **User-Agent** | Client info | `User-Agent: Mozilla/5.0` |
| **Accept** | Expected response type | `Accept: application/json` |
| **Content-Type** | Body type | `Content-Type: application/json` |
| **Content-Length** | Body size | `Content-Length: 88` |
| **Authorization** | Auth credentials | `Authorization: Bearer token123` |
| **Cookie** | Cookies | `Cookie: sessionId=abc` |
| **Cache-Control** | Caching directives | `Cache-Control: no-cache` |

---

## 📝 12. Summary, Cheat Sheet & Q&A

### 12.1 Summary
*   **HTTP:** Application-layer protocol, stateless, client-server model.
*   **Request-Response Cycle:** Client request → Server processing → Server response → Client processing.
*   **URL Structure:** `scheme://host:port/path?query`.
*   **Applications:** Web browsing, web services, APIs.
*   **History:** HTTP/0.9 (1991) → HTTP/1.0 (1996) → HTTP/1.1 (1997) → HTTP/2.0 (2015) → HTTP/3.0 (QUIC).
*   **Advantages:** Simple, human-readable, platform-independent, extensible.
*   **Disadvantages:** Statelessness, no default security, performance overhead.
*   **Methods:** GET (retrieve), POST (submit), PUT (update/create), DELETE (remove). Extra: PATCH, HEAD, OPTIONS.
*   **Status Codes:** 1xx (Info), 2xx (Success), 3xx (Redirect), 4xx (Client Error), 5xx (Server Error).
*   **Extra:** HTTPS, Cookies/Sessions, CORS, REST API, WebSockets, AJAX.

### 12.2 Cheat Sheet

```markdown
| HTTP Method | Purpose | Idempotent | Safe | Body |
|-------------|---------|------------|------|------|
| GET | Retrieve | Yes | Yes | No |
| POST | Submit | No | No | Yes |
| PUT | Update/Create | Yes | No | Yes |
| DELETE | Remove | Yes | No | No |
| PATCH | Partial Update | No | No | Yes |

| Status Code Class | Meaning |
|-------------------|---------|
| 1xx | Informational |
| 2xx | Success (200 OK, 201 Created) |
| 3xx | Redirection (301, 302, 304) |
| 4xx | Client Error (400, 401, 403, 404) |
| 5xx | Server Error (500, 502, 503) |

| Concept | Key Point |
|---------|-----------|
| HTTP | Stateless, client-server, plain text |
| HTTPS | HTTP + TLS encryption (port 443) |
| Cookies | Client-side state (session ID) |
| Sessions | Server-side state |
| CORS | Cross-origin request permission |
| REST | Architectural style (CRUD + HTTP) |
| WebSocket | Full-duplex real-time communication |
| AJAX | Async data fetch (no page reload) |
```

### 12.3 Self-Assessment Questions (PDF Answers - jahan tak available hain)
*Note: PDF mein SAQs ke answers cut hain, par yahan standard answers diye hain.*

1.  **What is HTTP?** Hypertext Transfer Protocol — application-layer protocol for web communication.
2.  **Is HTTP stateless?** Yes, each request is independent.
3.  **HTTP request ke parts?** Request line, headers, blank line, body.
4.  **HTTP response ke parts?** Status line, headers, blank line, body.
5.  **GET method purpose?** Resource retrieve karna (no side effects).
6.  **POST method purpose?** Data submit karna (create/update).
7.  **PUT vs POST?** PUT idempotent (update/create specific resource), POST non-idempotent (submit data).
8.  **DELETE method purpose?** Resource remove karna.
9.  **Status code 200?** OK (success).
10. **Status code 404?** Not Found.
11. **Status code 500?** Internal Server Error.
12. **HTTP vs HTTPS?** HTTPS encrypted (TLS), HTTP plain text.

### 12.4 Terminal Questions (Hints)
1.  **Explain HTTP request-response cycle.** (Refer Section 3)
2.  **What are the advantages and disadvantages of HTTP?** (Refer Sections 7, 8)
3.  **Explain HTTP methods (GET, POST, PUT, DELETE) with examples.** (Refer Section 9)
4.  **Explain HTTP status codes (1xx-5xx) with examples.** (Refer Section 10)
5.  **What is idempotence? Which methods are idempotent?** (Refer Section 9.6)
6.  **Differentiate HTTP and HTTPS.** (Refer Section 11.1)
7.  **What is CORS? Why is it needed?** (Refer Section 11.3)
8.  **Explain REST API principles.** (Refer Section 11.4)

### 12.5 Extra Practice Questions (Exam Special)
1.  What is the difference between PUT and PATCH?
2.  Explain the HEAD method. How does it differ from GET?
3.  What are cookies? How do they solve HTTP's statelessness?
4.  What is WebSocket? How is it different from HTTP?
5.  Explain the structure of an HTTP request with an example.
6.  What is the significance of HTTP status code 301 vs 302?
7.  Write a fetch API example to send a POST request.
8.  Why is HTTP considered "stateless"? What are its implications?

---
> **💡 Bhai ka Gyan:** Exam mein **HTTP Request-Response Cycle**, **HTTP Methods (GET/POST/PUT/DELETE) ke examples + idempotence**, **Status Codes (2xx, 4xx, 5xx)**, aur **HTTP vs HTTPS** ke questions pakke aate hain. Cookies/Sessions (statelessness solution) aur CORS (cross-origin) extra practice kar lena. REST API basics aur WebSockets ka concept bhi yaad rakhna. All the best! 🚀

# 🔢 Fundamentals of Computers & Digital Systems - Unit 8: Combinational Circuits - II

> **Course:** BCA - Semester 1  
> **Topic:** Half Subtractor, Full Subtractor, Binary Parallel Adder, Carry Propagation, Magnitude Comparator

---

## 📑 Table of Contents
1. [Introduction & Objectives](#-1-introduction--objectives)
2. [Half Subtractor (Complete)](#-2-half-subtractor-complete)
3. [Full Subtractor (Complete)](#-3-full-subtractor-complete)
4. [Binary Parallel Adder (Missing in PDF, Complete)](#-4-binary-parallel-adder-missing-in-pdf-complete)
5. [Carry Propagation (Missing in PDF, Complete)](#-5-carry-propagation-missing-in-pdf-complete)
6. [Magnitude Comparator (Missing in PDF, Complete)](#-6-magnitude-comparator-missing-in-pdf-complete)
7. [Extra Exam Topics (Ripple vs CLA, Delay, 2-bit Comparator)](#-7-extra-exam-topics-ripple-vs-cla-delay-2-bit-comparator)
8. [Summary, Cheat Sheet & Q&A](#-8-summary-cheat-sheet--qa)

---

## 📌 1. Introduction & Objectives

Combinational circuits digital electronics ke fundamental building blocks hain. Ye inputs ko process karke logical functions ke basis par outputs produce karte hain. Inki beauty hai **deterministic nature** — same inputs = same outputs.

Is unit mein hum 4 main circuits padhenge:
1.  **Half Subtractor:** Do single-bit numbers ka subtraction (Difference + Borrow).
2.  **Full Subtractor:** Teen bits ka subtraction (Minuend, Subtrahend, Borrow-in).
3.  **Binary Parallel Adder:** Multiple bits ka addition ek saath (4-bit adder).
4.  **Magnitude Comparator:** Do numbers compare karna (Greater, Equal, Less).

**Learning Objectives:**
*   Half subtractor mein binary subtraction ka concept samajhna.
*   Full subtractor mein borrow-in aur borrow-out ka role samajhna.
*   4-bit binary parallel adder implement karna (Full Adders se).
*   Binary addition mein carry propagation delay investigate karna.
*   Magnitude comparator design aur simulate karna.

---

## ➖ 2. Half Subtractor (Complete)

**Definition:** Half subtractor ek combinational circuit hai jo **do single-bit binary numbers** ka subtraction karta hai. Iske 2 inputs aur 2 outputs hote hain.

### 2.1 Inputs & Outputs

| Type | Name | Description |
| :--- | :--- | :--- |
| **Input A** | Minuend | Jis bit mein se subtract karna hai. |
| **Input B** | Subtrahend | Jo bit subtract karni hai. |
| **Output D** | Difference | Subtraction ka result (A - B). |
| **Output Bout** | Borrow | Agar B > A, toh borrow 1 set hota hai. |

### 2.2 Truth Table

| A | B | Difference (D) | Borrow (Bout) |
| :--- | :--- | :--- | :--- |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 |

**Explanation:**
*   **0 - 0:** No subtraction needed → D=0, Bout=0.
*   **0 - 1:** Larger from smaller → Borrow needed → D=1, Bout=1.
*   **1 - 0:** Simple subtraction → D=1, Bout=0.
*   **1 - 1:** Equal values → D=0, Bout=0.

### 2.3 Boolean Expressions (PDF K-Map se)

**Difference (D):**
*   K-Map minterms: (0,1) aur (1,0)
*   **SOP:** \(D = A'B + AB'\)
*   **Simplified:** \(D = A \oplus B\) (XOR)

**Borrow (Bout):**
*   K-Map minterm: (0,1) only
*   **SOP:** \(B_{out} = A'B\)
*   **Simplified:** \(B_{out} = A' \cdot B\) (NOT A AND B)

### 2.4 Implementation (Circuit Diagram)

**Gates Required:**
1.  **XOR Gate:** Inputs A, B → Output Difference (D)
2.  **NOT Gate:** Input A → Output A'
3.  **AND Gate:** Inputs A', B → Output Borrow (Bout)

```
A ----|-------| XOR |------- D (Difference)
      |       |-----|
      |         |
B ----|---------|------- Bout (Borrow)
              AND
      A ----| NOT |---- A'
```

**Working:**
*   XOR gate tab 1 deta hai jab A aur B different hain (difference ke liye).
*   NOT A + AND B tab 1 deta hai jab A=0 aur B=1 (borrow ke liye).

### 2.5 Advantages of Half Subtractor (PDF ke 5 Points)

| # | Advantage | Explanation |
| :--- | :--- | :--- |
| **1** | **Simplicity** | Simple design, basic logic gates se easy implement. |
| **2** | **Speed** | Simple hai, previous carry/borrow handle nahi karta, toh fast. |
| **3** | **Foundation** | Full subtractor aur ALU ke liye building block. |
| **4** | **No External Dependency** | Independently kaam karta hai, kisi external input ki zaroorat nahi. |
| **5** | **Educational Value** | Digital circuits aur binary arithmetic seekhne ke liye best tool. |

### 2.6 Disadvantages of Half Subtractor (PDF ke 5 Points)

| # | Disadvantage | Explanation |
| :--- | :--- | :--- |
| **1** | **Limited Functionality** | Sirf 2 single-bit numbers subtract kar sakta hai. Borrow-in nahi le sakta. |
| **2** | **Not Scalable** | Multi-bit ke liye multiple half subtractors + extra logic chahiye. |
| **3** | **Inefficient for Large Ops** | Borrow-in capability nahi hai, toh large binary numbers ke liye unsuitable. |
| **4** | **No Carry-Over Handling** | Chained subtraction ke liye carry-over/borrow-in feature nahi hai. |
| **5** | **Narrow Application Scope** | Limited arithmetic operations ki wajah se applications restricted hain. |

### 2.7 Applications of Half Subtractor (PDF ke 8 Points)

| # | Application | Description |
| :--- | :--- | :--- |
| **1** | **Digital Arithmetic Units** | Calculators/simple computers ke ALU mein initial subtraction step. |
| **2** | **Computational Logic Teaching** | Binary subtraction principles illustrate karne ke liye. |
| **3** | **Initial Subtraction Stage** | Multi-stage circuits mein jahan borrow-in ki zaroorat nahi. |
| **4** | **Error Detection** | Parity/checksum calculation mein single-bit subtraction ke liye. |
| **5** | **Difference Detection Circuits** | Do binary signals ka difference detect karne ke liye. |
| **6** | **Prototype Development** | Basic subtraction ke prototyping/testing mein. |
| **7** | **Digital Counters & Registers** | Specific counters/registers mein single-bit subtraction ke liye. |
| **8** | **Signal Processing** | Binary signal ko conditionally decrement karne ke liye. |

---

## ➖ 3. Full Subtractor (Complete)

**Definition:** Full subtractor ek combinational circuit hai jo **teen bits** ka subtraction karta hai: Minuend (A), Subtrahend (B), aur Borrow-in (Bin). Ye multi-bit subtraction ke liye suitable hai kyunki previous stage ka borrow handle kar sakta hai.

### 3.1 Inputs & Outputs

| Type | Name | Description |
| :--- | :--- | :--- |
| **Input A** | Minuend | Jis bit mein se subtract karna hai. |
| **Input B** | Subtrahend | Jo bit subtract karni hai. |
| **Input Bin** | Borrow-in | Previous lower significant bit se borrow. |
| **Output D** | Difference | A - B - Bin ka result. |
| **Output Bout** | Borrow-out | Agar subtrahend > (minuend + borrow-in), toh 1 set hota hai. |

### 3.2 Truth Table (PDF)

| A | B | Bin | D | Bout |
| :--- | :--- | :--- | :--- | :--- |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 | 0 |
| 1 | 1 | 1 | 1 | 1 |

**PDF ke Rules:**
*   A=1, B=0 → D=1 (Bin regardless), Bout=0.
*   A=B (dono 0 ya 1) → D = Bin, Bout = 1 only if B=1 and Bin=1.
*   A=0, B=1 → D = inverse of Bin, Bout=1.

### 3.3 Boolean Expressions (PDF Derivation)

**Difference (D):**
*   **K-Map:** Minterms (1,2,4,7)
*   **Derivation:**
    \[
    D = A'B'Bin + A'BBin' + AB'Bin' + ABBin
    \]
    \[
    = Bin(A'B' + AB) + Bin'(A'B + AB')
    \]
    \[
    = Bin(A \text{ XNOR } B) + Bin'(A \text{ XOR } B)
    \]
    \[
    = Bin(A \text{ XOR } B)' + Bin'(A \text{ XOR } B)
    \]
    \[
    = Bin \text{ XOR } (A \text{ XOR } B)
    \]
*   **Final:** \(D = A \oplus B \oplus Bin\)

**Borrow (Bout):**
*   **K-Map:** Minterms (1,2,3,7)
*   **Derivation:**
    \[
    B_{out} = A'B'Bin + A'BBin' + A'BBin + ABBin
    \]
    \[
    = A'Bin(B' + B) + A'B(Bin' + Bin) + BBin(A' + A)
    \]
*   **Final:** \(B_{out} = A'Bin + A'B + BBin\)

> [!WARNING]
> **PDF Typo:** PDF mein ek line mein "Bout = A'B + Bin(A⊕B)" likha hai, jo galat hai (0-0-1 ke liye 0 dega, par truth table 1 hai). Sahi formula **\(B_{out} = A'Bin + A'B + BBin\)** hai (jo PDF ke final derivation mein hai).

### 3.4 Implementation of Full Subtractor (PDF)

**Gates Required:**
1.  **Two XOR Gates:** Difference ke liye.
    *   First XOR: A ⊕ B
    *   Second XOR: (A ⊕ B) ⊕ Bin = D
2.  **Two AND Gates + One OR Gate:** Borrow-out ke liye.
    *   AND 1: A'Bin
    *   AND 2: A'B (ya BBin, depending on grouping)
    *   OR: Sum of AND outputs = Bout

> **PDF ke according:** Two XOR gates (difference), Two AND gates + one OR gate (borrow-out).

### 3.5 Advantages & Disadvantages of Full Subtractor (PDF mein missing, standard)

**Advantages:**
1.  **Borrow-in Handling:** Previous stage ka borrow handle kar sakta hai → multi-bit subtraction possible.
2.  **Cascadable:** Multiple full subtractors cascade karke multi-bit subtractor ban sakta hai.
3.  **Building Block:** ALUs aur complex arithmetic circuits ke liye fundamental.
4.  **Complete Subtraction:** Half subtractor se zyada complete functionality.
5.  **Efficient for Multi-Bit:** Ripple borrow subtractors ke liye suitable.

**Disadvantages:**
1.  **More Complex:** Half subtractor se zyada gates required (2 XOR, 2 AND, 1 OR).
2.  **Higher Cost:** More components = more cost.
3.  **Propagation Delay:** Cascaded stages mein borrow propagation delay accumulate hota hai.
4.  **Still Single-Bit per Stage:** Multi-bit ke liye cascade karna padta hai.
5.  **Power Consumption:** More gates = more power.

---

## ➕ 4. Binary Parallel Adder (Missing in PDF, Complete)

> [!WARNING]
> PDF mein ye section cut ho gaya tha. Ye standard exam content hai.

**Definition:** Binary Parallel Adder ek combinational circuit hai jo **multiple bits ka addition** ek saath karta hai. Iske liye multiple Full Adders ko cascade kiya jata hai.

### 4.1 4-Bit Parallel Adder Construction

**Components:** 4 Full Adders (FA0, FA1, FA2, FA3)

**Inputs:**
*   A3 A2 A1 A0 (4-bit number A)
*   B3 B2 B1 B0 (4-bit number B)
*   C0 (Carry-in, usually 0)

**Outputs:**
*   S3 S2 S1 S0 (4-bit Sum)
*   C4 (Final Carry-out)

**Connection:**
*   FA0: A0, B0, C0 → S0, C1
*   FA1: A1, B1, C1 → S1, C2
*   FA2: A2, B2, C2 → S2, C3
*   FA3: A3, B3, C3 → S3, C4

**Diagram (Conceptual):**
```
A0 B0 C0 → [FA0] → S0, C1
A1 B1 C1 → [FA1] → S1, C2
A2 B2 C2 → [FA2] → S2, C3
A3 B3 C3 → [FA3] → S3, C4
```
*Har FA ka Cout next FA ka Cin banta hai.*

> [!NOTE]
> **Ripple Carry Adder (RCA):** Isi 4-bit parallel adder ko Ripple Carry Adder bhi kehte hain kyunki carry ek stage se dusri stage tak "ripple" karti hai.

### 4.2 Applications of Parallel Adder
1.  **Arithmetic Logic Units (ALUs):** CPU mein addition operations.
2.  **Calculators:** Multi-digit addition.
3.  **Digital Signal Processing:** Sample values ka addition.
4.  **Address Calculation:** Memory address computation.
5.  **Checksum Calculation:** Data integrity checks.

### 4.3 Limitations of Parallel Adder
1.  **Carry Propagation Delay:** Carry ko LSB se MSB tak propagate hone mein time lagta hai.
2.  **Speed Limited:** Worst case delay = n × per-stage delay.
3.  **Not for Very Large Numbers:** 32-bit/64-bit ke liye ripple carry adder slow hota hai (CLA use karte hain).
4.  **Hardware Complexity:** 4-bit ke liye 4 Full Adders chahiye.

---

## ⏳ 5. Carry Propagation (Missing in PDF, Complete)

> [!WARNING]
> PDF mein ye section cut ho gaya tha. Ye standard exam content hai.

**Definition:** Carry Propagation wo phenomenon hai jisme addition ke dauran carry ek stage se next stage tak travel karti hai.

### 5.1 Carry Propagation in Parallel Adder

**Problem:** 4-bit Ripple Carry Adder mein:
*   C1 depends on C0 (FA0 ka output)
*   C2 depends on C1 (FA1 ka output)
*   C3 depends on C2
*   C4 depends on C3

**Worst Case:** Agar carry har stage mein generate hoti hai, toh C4 tab tak valid nahi hota jab tak C1, C2, C3 sequentially compute na ho jaye.

**Propagation Delay:**
\[
\text{Total Delay} = n \times t_{FA}
\]
Jahan \(n\) = number of stages, \(t_{FA}\) = delay per full adder.

**Example (4-bit):** Agar har FA ka delay 10 ns hai, toh worst case delay = 4 × 10 = 40 ns.

### 5.2 Difference: Parallel Adder vs Carry Propagation (PDF SAQ-4)

| Feature | Binary Parallel Adder | Carry Propagation |
| :--- | :--- | :--- |
| **Kya hai?** | Circuit jo addition karta hai. | Phenomenon jo addition ke dauran hota hai. |
| **Type** | Hardware structure | Timing limitation |
| **Role** | Sum aur carry compute karta hai. | Carry ka stage-to-stage travel |
| **Problem** | — | Speed limit karta hai (ripple effect) |
| **Solution** | Carry Lookahead Adder (CLA) | CLA mein carry advance mein compute hoti hai. |

### 5.3 Solution: Carry Lookahead Adder (CLA)
*   **Generate (G):** \(G_i = A_i \cdot B_i\) (carry generated at stage i)
*   **Propagate (P):** \(P_i = A_i \oplus B_i\) (carry propagated through stage i)
*   **Carry Formula:** \(C_{i+1} = G_i + P_i \cdot C_i\)
*   **Advantage:** Carries advance mein compute hote hain, delay kam hota hai.
*   **Disadvantage:** More complex circuitry, higher cost.

---

## ⚖️ 6. Magnitude Comparator (Missing in PDF, Complete)

> [!WARNING]
> PDF mein ye section cut ho gaya tha. Ye standard exam content hai.

**Definition:** Magnitude Comparator ek combinational circuit hai jo **do binary numbers compare** karta hai aur batata hai ki kaun bada hai, equal hai, ya chhota hai.

**Outputs (3):**
*   A > B (Greater)
*   A = B (Equal)
*   A < B (Less)

### 6.1 1-Bit Magnitude Comparator

**Truth Table:**

| A | B | A>B | A=B | A<B |
| :--- | :--- | :--- | :--- | :--- |
| 0 | 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 0 | 1 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 | 0 |

**Boolean Expressions:**
*   **A > B:** \(A \cdot B'\)
*   **A < B:** \(A' \cdot B\)
*   **A = B:** \(A'B' + AB = A \text{ XNOR } B\)

**Implementation:**
*   AND gate (A, B') for A>B
*   AND gate (A', B) for A<B
*   XNOR gate for A=B

### 6.2 2-Bit Magnitude Comparator (Extra)

Do 2-bit numbers A (A1A0) aur B (B1B0) compare karna.

**Approach:** Pehle MSB (A1, B1) compare karo. Agar equal hai, toh LSB (A0, B0) compare karo.

**Expressions:**
*   \(A>B = (A_1 B_1') + (A_1 \text{ XNOR } B_1)(A_0 B_0')\)
*   \(A<B = (A_1' B_1) + (A_1 \text{ XNOR } B_1)(A_0' B_0)\)
*   \(A=B = (A_1 \text{ XNOR } B_1)(A_0 \text{ XNOR } B_0)\)

### 6.3 Applications of Magnitude Comparator
1.  **Decision Making:** Control systems mein comparison.
2.  **Sorting:** Numbers ko order mein arrange karna.
3.  **ALUs:** Comparison instructions (CMP).
4.  **Process Control:** Threshold detection.
5.  **Address Decoding:** Memory address comparison.

---

## 📊 7. Extra Exam Topics (Ripple vs CLA, Delay, 2-bit Comparator)

> [!IMPORTANT]
> Ye topics PDF mein nahi hain, par exams mein pakke aate hain.

### 7.1 Half Subtractor vs Full Subtractor Comparison

| Feature | Half Subtractor | Full Subtractor |
| :--- | :--- | :--- |
| **Inputs** | 2 (A, B) | 3 (A, B, Bin) |
| **Outputs** | 2 (D, Bout) | 2 (D, Bout) |
| **Borrow-in** | No | Yes |
| **Multi-bit Subtraction** | Not possible | Possible (cascade) |
| **Gates** | XOR + NOT + AND | 2 XOR + 2 AND + OR |
| **Complexity** | Simple | Complex |
| **Use** | Single-bit, teaching | Multi-bit, ALU |

### 7.2 Ripple Carry Adder vs Carry Lookahead Adder

| Feature | Ripple Carry Adder (RCA) | Carry Lookahead Adder (CLA) |
| :--- | :--- | :--- |
| **Carry Computation** | Sequential (ripple) | Parallel (advance) |
| **Delay** | O(n) — linear | O(log n) — faster |
| **Hardware** | Simple (n Full Adders) | Complex (extra gates) |
| **Cost** | Low | High |
| **Speed** | Slow for large n | Fast |
| **Use** | Small adders | High-speed ALUs |

### 7.3 Propagation Delay Calculation (Example)

**Question:** 4-bit Ripple Carry Adder mein har Full Adder ka delay 20 ns hai. Worst case propagation delay kya hoga?

**Answer:**
\[
\text{Delay} = n \times t_{FA} = 4 \times 20 \text{ ns} = 80 \text{ ns}
\]
(Worst case: carry LSB se MSB tak propagate karti hai)

### 7.4 NAND-Only Implementation (Extra)
*   Half Subtractor ko sirf NAND gates se implement kiya ja sakta hai (Universal Gate).
*   Full Subtractor bhi NAND-only implement ho sakta hai.
*   **Count:** Half Subtractor = 5 NAND gates (approx), Full Subtractor = 9 NAND gates (approx).

### 7.5 BCD Adder (Quick Intro)
*   **Kya hai?** Binary Coded Decimal (BCD) numbers ko add karta hai.
*   **Correction:** Agar sum > 9 ya carry generate ho, toh +6 (0110) add karte hain.
*   **Use:** Calculators, digital clocks.

---

## 📝 8. Summary, Cheat Sheet & Q&A

### 8.1 Summary
*   **Half Subtractor:** 2 inputs (A, B), 2 outputs (D, Bout). \(D = A \oplus B\), \(B_{out} = A'B\). Simple, single-bit only.
*   **Full Subtractor:** 3 inputs (A, B, Bin), 2 outputs (D, Bout). \(D = A \oplus B \oplus Bin\), \(B_{out} = A'Bin + A'B + BBin\). Multi-bit possible.
*   **Binary Parallel Adder:** Multiple Full Adders cascade karke multi-bit addition. 4-bit adder = 4 FAs.
*   **Carry Propagation:** Carry ka stage-to-stage travel. Ripple effect speed limit karta hai. Solution: CLA.
*   **Magnitude Comparator:** 2 numbers compare karta hai (>, =, <). 1-bit: \(A>B = AB'\), \(A<B = A'B\), \(A=B = A \text{ XNOR } B\).

### 8.2 Cheat Sheet

```markdown
| Circuit | Inputs | Outputs | Key Expressions |
|---------|--------|---------|-----------------|
| Half Subtractor | A, B | D, Bout | D=A⊕B, Bout=A'B |
| Full Subtractor | A, B, Bin | D, Bout | D=A⊕B⊕Bin, Bout=A'Bin+A'B+BBin |
| 1-bit Comparator | A, B | A>B, A=B, A<B | AB', A XNOR B, A'B |

| Adder Type | Delay | Hardware | Speed |
|------------|-------|----------|-------|
| Ripple Carry | O(n) | Simple | Slow |
| Carry Lookahead | O(log n) | Complex | Fast |
```

### 8.3 Self-Assessment Questions (PDF Answers)

1.  **How many inputs does a half subtractor have?** (b) 2.
2.  **What are the outputs of a half subtractor?** (c) Difference and Borrow.
3.  **Which logic gates are used to construct a half subtractor?** (b) XOR and AND gates (with NOT for borrow).
4.  **In a half subtractor, what does the 'borrow out' signify?** (c) The need to borrow a bit from the next higher bit for subtraction.

### 8.4 Terminal Questions (Hints)
1.  **Explain Half Subtractor with truth table and circuit diagram.** (Refer Section 2)
2.  **Explain Full Subtractor with truth table, K-Map, and circuit diagram.** (Refer Section 3)
3.  **What are the advantages and disadvantages of Half Subtractor?** (Refer Section 2.5, 2.6)
4.  **Explain 4-bit Binary Parallel Adder.** (Refer Section 4.1)
5.  **What is Carry Propagation? How can it be reduced?** (Refer Section 5)
6.  **Design a 1-bit Magnitude Comparator.** (Refer Section 6.1)
7.  **Differentiate between Half Subtractor and Full Subtractor.** (Refer Section 7.1)
8.  **Compare Ripple Carry Adder and Carry Lookahead Adder.** (Refer Section 7.2)

### 8.5 Extra Practice Questions (Exam Special)
1.  Derive the Boolean expression for Full Subtractor's Borrow using K-Map.
2.  Implement a Full Subtractor using two Half Subtractors and an OR gate.
3.  Calculate the propagation delay for an 8-bit Ripple Carry Adder if each FA has 15 ns delay.
4.  Design a 2-bit Magnitude Comparator.
5.  What is the difference between Borrow and Carry?
6.  How many Full Adders are required for a 16-bit parallel adder?

---
> **💡 Bhai ka Gyan:** Exam mein **Half Subtractor vs Full Subtractor (Truth Table + Circuit)**, **Full Subtractor ka K-Map derivation**, **Binary Parallel Adder (4-bit)**, aur **Carry Propagation (Delay calculation)** ke questions pakke aate hain. Magnitude Comparator ka 1-bit version aur Ripple vs CLA comparison bhi yaad rakhna. Full Subtractor ka correct Bout formula (\(A'Bin + A'B + BBin\)) zarur practice karna, PDF mein typo hai. All the best! 🚀

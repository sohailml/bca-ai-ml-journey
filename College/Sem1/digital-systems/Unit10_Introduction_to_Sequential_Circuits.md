# 🔢 Fundamentals of Computers & Digital Systems - Unit 10: Introduction to Sequential Circuits

> **Course:** BCA - Semester 1  
> **Topic:** Latches, Flip-Flops (SR, JK, D, T), Sequential Circuit Basics

---

## 📑 Table of Contents
1. [Introduction & Objectives](#-1-introduction--objectives)
2. [Sequential vs Combinational Circuits](#-2-sequential-vs-combinational-circuits)
3. [Latches (Complete)](#-3-latches-complete)
   - [SR Latch](#31-sr-latch)
   - [Gated SR Latch](#32-gated-sr-latch)
   - [D Latch](#33-d-latch)
   - [Gated D Latch](#34-gated-d-latch)
   - [JK Latch](#35-jk-latch)
   - [T Latch](#36-t-latch)
   - [Advantages & Drawbacks of Latches](#37-advantages--drawbacks-of-latches)
4. [Flip-Flops (Missing in PDF, Complete)](#-4-flip-flops-missing-in-pdf-complete)
   - [Overview & Edge Triggering](#41-overview--edge-triggering)
   - [SR Flip-Flop](#42-sr-flip-flop)
   - [JK Flip-Flop](#43-jk-flip-flop)
   - [D Flip-Flop](#44-d-flip-flop)
   - [T Flip-Flop](#45-t-flip-flop)
   - [Flip-Flop Conversion (Extra)](#46-flip-flop-conversion-extra)
5. [Master-Slave Flip-Flop (Extra Exam Topic)](#-5-master-slave-flip-flop-extra-exam-topic)
6. [Race-Around Condition & Timing (Extra)](#-6-race-around-condition--timing-extra)
7. [Latch vs Flip-Flop (Exam Important)](#-7-latch-vs-flip-flop-exam-important)
8. [Summary, Cheat Sheet & Q&A](#-8-summary-cheat-sheet--qa)

---

## 📌 1. Introduction & Objectives

**Sequential Circuits kya hote hain?** Ye wo digital circuits hain jo **present inputs + past inputs (states)** dono par depend karte hain. Inme **memory elements** (flip-flops) hote hain jo previous state store karte hain.

*   **Combinational Circuits:** Output = f(current inputs) only.
*   **Sequential Circuits:** Output = f(current inputs, previous states).

**Types of Sequential Circuits:**
1.  **Synchronous Sequential Circuits:** State changes clock signal ke saath (most common). Predictable behavior.
2.  **Asynchronous Sequential Circuits:** State changes immediately with input changes (no clock). Complex, used where immediate response needed.

**Learning Objectives:**
*   Sequential circuits ke components identify karna.
*   Latches aur flip-flops ka difference recall karna.
*   Basic latches/flip-flops ke truth tables yaad rakhna.
*   Latches/flip-flops memory elements kaise hote hain, describe karna.
*   SR, JK, D, T flip-flops ka behavior compare karna.

---

## ⚖️ 2. Sequential vs Combinational Circuits

| Feature | Combinational Circuit | Sequential Circuit |
| :--- | :--- | :--- |
| **Output Depends On** | Current inputs only | Current inputs + Previous states |
| **Memory Elements** | No | Yes (Latches/Flip-Flops) |
| **Feedback** | No | Yes |
| **Examples** | Adders, MUX, Decoder | Counters, Registers, Flip-Flops |
| **Clock** | Not needed | Needed (synchronous) |

> [!IMPORTANT]
> **Memory Element kya hai?** Ek circuit jo **1 bit** data store kar sakta hai aur feedback ke through maintain karta hai. Latches aur Flip-Flops dono memory elements hain.

---

## 🔒 3. Latches (Complete)

**Definition:** A latch is a digital electronic circuit that can store **a single bit** of data and has **two stable states**. Because it has two stable states, it is also known as a **bistable multivibrator**.

*   **Two States:** Set (Q=1) and Reset (Q=0), High or Low.
*   **Feedback Loop:** Data store karne ke liye feedback use karta hai.
*   **Level-Sensitive:** No clock signal, changes state immediately with input triggers (enable signal par depend karta hai).

**Types of Latches (PDF ke 6 Types):**
1.  SR Latch
2.  Gated SR Latch
3.  D Latch
4.  Gated D Latch
5.  JK Latch
6.  T Latch

---

### 3.1 SR Latch (Set-Reset Latch)

**Definition:** SR latch ke 2 inputs hain: **Set (S)** aur **Reset (R)**, aur 2 outputs: **Q** aur **Q'** (complement). Set input Q ko high karta hai, Reset input Q ko low karta hai.

**Components (NOR-based):**
*   2 NOR gates, cross-coupled (feedback loop).
*   Output of each NOR gate connected to input of other.

**Truth Table:**

| S (Set) | R (Reset) | Q (Output) | Q' (Complement) |
| :--- | :--- | :--- | :--- |
| 0 | 0 | **No Change** (Hold) | **No Change** |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | **Invalid** | **Invalid** |

**Working:**
*   **S=1, R=0:** Set mode → Q=1, Q'=0.
*   **S=0, R=1:** Reset mode → Q=0, Q'=1.
*   **S=0, R=0:** Hold mode → Previous state retain.
*   **S=1, R=1:** Invalid (both outputs try to go low, unstable).

> [!WARNING]
> **Invalid State:** Jab S=1 aur R=1 dono ho jayein, toh latch ambiguous state mein aa jata hai. Ye avoid karna chahiye. Isi problem ko solve karne ke liye **JK Latch** aaya.

**Characteristics:**
*   Set aur Reset inputs se state control hoti hai.
*   Dono active hone par invalid state.

---

### 3.2 Gated SR Latch

**Definition:** Gated SR Latch mein ek **Enable (E)** control signal add hota hai jo decide karta hai kab latch S aur R inputs ko respond karega.

*   **E = 0:** Latch S/R changes ko ignore karta hai (holds state).
*   **E = 1:** Latch normal SR latch ki tarah kaam karta hai.

**Components (NAND-based):**
*   **First Level:** 2 NAND gates (S, R inputs, gated by Enable).
*   **Second Level:** 2 cross-coupled NAND gates (core SR latch).

**Truth Table:**

| E | S | R | Q | Q' |
| :--- | :--- | :--- | :--- | :--- |
| 0 | 0 | 0 | latch | latch |
| 0 | 0 | 1 | latch | latch |
| 0 | 1 | 0 | latch | latch |
| 0 | 1 | 1 | latch | latch |
| 1 | 0 | 0 | latch | latch |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0* | 0* |

*Invalid (avoid karo).

**Working:**
*   **E=0 (Disable):** S/R kuch bhi ho, latch state retain karta hai.
*   **E=1, S=0, R=1:** Reset → Q=0.
*   **E=1, S=1, R=0:** Set → Q=1.
*   **E=1, S=0, R=0:** Hold (no change).
*   **E=1, S=1, R=1:** Invalid.

---

### 3.3 D Latch (Data/Delay Latch)

**Definition:** D latch mein sirf **ek data input (D)** aur **ek enable input** hota hai. Enable high hone par Q = D ho jata hai. Enable low hone par Q hold karta hai.

**Truth Table:**

| E | D | Q | Q' |
| :--- | :--- | :--- | :--- |
| 0 | 0 | latch | latch |
| 0 | 1 | latch | latch |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

**Components:**
*   **AND Gates (2):** Enable aur D signal control karte hain.
*   **NOT Gate:** Enable ka complement banata hai.
*   **NOR/NAND Gates (2):** Cross-coupled bistable element.

**Characteristics:**
*   Sirf ek data input → ambiguous states nahi.
*   **"Transparent" Latch:** Enabled hone par output directly input follow karta hai.
*   Flip-flops ke liye building block.

---

### 3.4 Gated D Latch

**Definition:** Gated D latch mein **DATA** aur **ENABLE** do inputs hote hain. ENABLE = 1 par output DATA ko mirror karta hai. ENABLE = 0 par output unaffected.

*   **Construction:** Gated SR latch mein S aur R ke beech **inverter** lagakar D latch ban jata hai.

**Truth Table:** (Same as D Latch)

| E | D | Q | Q' |
| :--- | :--- | :--- | :--- |
| 0 | 0 | latch | latch |
| 0 | 1 | latch | latch |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

**Note:** Outputs hamesha inverse hote hain (Q aur Q').

---

### 3.5 JK Latch

**Definition:** JK latch SR latch jaisa hai, par **invalid state (S=1, R=1)** ko handle karta hai. Jab J=1 aur K=1 dono ho, toh output **toggle** ho jata hai.

**Truth Table:**

| Clock | J | K | Q(n+1) | State |
| :--- | :--- | :--- | :--- | :--- |
| 0 | X | X | Q(n) | Hold |
| 1 | 0 | 0 | Q(n) | Hold |
| 1 | 0 | 1 | 0 | Reset |
| 1 | 1 | 0 | 1 | Set |
| 1 | 1 | 1 | Q'(n) | **Toggle** |

**Working:**
*   **J=0, K=0:** Hold (no change).
*   **J=0, K=1:** Reset (Q=0).
*   **J=1, K=0:** Set (Q=1).
*   **J=1, K=1:** Toggle (Q flips).

**Characteristics:**
*   J aur K same ho sakte hain without invalid state.
*   SR latch ki indeterminate state problem solve karta hai.

---

### 3.6 T Latch (Toggle Latch)

**Definition:** JK latch ke dono inputs (J, K) ko **join** karke T latch banta hai. Jab T = 1, output toggle hota hai. T = 0 par hold.

**Truth Table:**

| T | Q | Q' |
| :--- | :--- | :--- |
| 0 | 0 | 0 |
| 1 | 0 | 1 |
| 0 | 1 | 0 |
| 1 | 1 | 0 |

*Note: PDF ka table thoda confusing hai. Standard T latch: T=0 → Hold, T=1 → Toggle.*

**Standard Truth Table:**

| T | Q(n+1) | Action |
| :--- | :--- | :--- |
| 0 | Q(n) | Hold |
| 1 | Q'(n) | Toggle |

---

### 3.7 Advantages & Drawbacks of Latches

**Advantages (PDF ke 6 Points):**

| # | Advantage | Explanation |
| :--- | :--- | :--- |
| **1** | **Simplicity** | Simple design, easy to understand/implement. |
| **2** | **Speed** | Simple hone ki wajah se states very quickly switch hote hain. |
| **3** | **Low Power Consumption** | Clock signal nahi chahiye, toh kam power. |
| **4** | **Cost-effective** | Inexpensive production. |
| **5** | **Transparency** | Level-sensitive latches enabled hone par input directly output ko pass karte hain. |
| **6** | **Versatility** | Flip-flops, counters, registers ke building blocks. |

**Drawbacks (PDF ke 2 Points):**

| # | Drawback | Explanation |
| :--- | :--- | :--- |
| **1** | **Sensitivity to Glitches** | Level-sensitive hone ki wajah se enable line par glitches se unintended state changes. |
| **2** | **Timing Challenges** | Asynchronous nature precise timing control mein disadvantage, race conditions possible. |

---

## 🔄 4. Flip-Flops (Missing in PDF, Complete)

> [!WARNING]
> PDF page 13 par cut ho gayi thi. Flip-Flops ka section ToC mein hai (pages 17-30) par content missing hai. Ye standard exam content hai.

### 4.1 Overview & Edge Triggering

**Definition:** Flip-flop ek **edge-triggered** memory element hai jo **single bit** store karta hai, par **clock signal** se control hota hai. State change sirf clock ke specific edge par hota hai (rising ya falling).

**Latch vs Flip-Flop (Key Difference):**
*   **Latch:** Level-sensitive (enable high hone tak transparent).
*   **Flip-Flop:** Edge-triggered (sirf clock edge par change).

**Types of Flip-Flops:**
1.  SR Flip-Flop
2.  JK Flip-Flop
3.  D Flip-Flop
4.  T Flip-Flop

---

### 4.2 SR Flip-Flop

**Definition:** SR latch ka edge-triggered version. Clock edge par S aur R inputs ke according state change hoti hai.

**Truth Table (Positive Edge-Triggered):**

| Clock Edge | S | R | Q(n+1) | Action |
| :--- | :--- | :--- | :--- | :--- |
| ↑ | 0 | 0 | Q(n) | Hold |
| ↑ | 0 | 1 | 0 | Reset |
| ↑ | 1 | 0 | 1 | Set |
| ↑ | 1 | 1 | **Invalid** | Avoid |

**Characteristic Equation:** \(Q(n+1) = S + R'Q(n)\), with \(S \cdot R = 0\) (constraint).

---

### 4.3 JK Flip-Flop (Most Important)

**Definition:** SR flip-flop ka improved version. Invalid state (S=1, R=1) ko **toggle** action se replace karta hai.

**Truth Table (Positive Edge-Triggered):**

| Clock Edge | J | K | Q(n+1) | Action |
| :--- | :--- | :--- | :--- | :--- |
| ↑ | 0 | 0 | Q(n) | Hold |
| ↑ | 0 | 1 | 0 | Reset |
| ↑ | 1 | 0 | 1 | Set |
| ↑ | 1 | 1 | Q'(n) | **Toggle** |

**Characteristic Equation:** \(Q(n+1) = JQ'(n) + K'Q(n)\)

**Excitation Table:**

| Q(n) → Q(n+1) | J | K |
| :--- | :--- | :--- |
| 0 → 0 | 0 | X |
| 0 → 1 | 1 | X |
| 1 → 0 | X | 1 |
| 1 → 1 | X | 0 |

> [!IMPORTANT]
> **JK Flip-Flop sabse versatile hai:** Hold, Reset, Set, Toggle — chaaron actions possible. Isliye counters aur registers mein extensively use hota hai.

---

### 4.4 D Flip-Flop (Data/Delay Flip-Flop)

**Definition:** D flip-flop mein sirf ek input **D** hota hai. Clock edge par Q = D ho jata hai. Ye **delay element** ki tarah kaam karta hai (input ko ek clock cycle delay karta hai).

**Truth Table:**

| Clock Edge | D | Q(n+1) | Action |
| :--- | :--- | :--- | :--- |
| ↑ | 0 | 0 | Reset |
| ↑ | 1 | 1 | Set |

**Characteristic Equation:** \(Q(n+1) = D\)

**Use:** Registers, shift registers, data storage, pipeline stages.

---

### 4.5 T Flip-Flop (Toggle Flip-Flop)

**Definition:** T flip-flop mein ek input **T** hota hai. T = 1 par clock edge par output toggle hota hai. T = 0 par hold.

**Truth Table:**

| Clock Edge | T | Q(n+1) | Action |
| :--- | :--- | :--- | :--- |
| ↑ | 0 | Q(n) | Hold |
| ↑ | 1 | Q'(n) | Toggle |

**Characteristic Equation:** \(Q(n+1) = T \oplus Q(n)\)

**Use:** Counters, frequency dividers (har clock edge par toggle → frequency half).

---

### 4.6 Flip-Flop Conversion (Extra Exam Topic)

**Concept:** Ek flip-flop ko dusre type mein convert karna (excitation table + K-map se).

**Examples:**
*   **JK → D:** J = D, K = D'
*   **JK → T:** J = K = T
*   **SR → D:** S = D, R = D'
*   **D → T:** D = T ⊕ Q(n)

**Steps:**
1.  Desired flip-flop ka excitation table banao.
2.  Available flip-flop ka excitation table se compare karo.
3.  K-Map se input expressions derive karo.

---

## 🏗️ 5. Master-Slave Flip-Flop (Extra Exam Topic)

> [!IMPORTANT]
> PDF mein nahi hai, par exams mein JK flip-flop ke race-around problem ke solution ke liye pucha jata hai.

**Problem:** JK flip-flop mein J=K=1 (toggle) par, agar clock pulse wide hai, toh output multiple times toggle kar sakta hai (race-around condition).

**Solution:** Master-Slave configuration.

**Working:**
*   **Master Flip-Flop:** Clock high (1) par enabled, inputs capture karta hai.
*   **Slave Flip-Flop:** Clock low (0) par enabled, master ka output slave mein transfer hota hai.
*   **Result:** Output sirf clock ke falling edge par change hota hai (master-slave JK flip-flop = negative edge-triggered).

**Diagram (Conceptual):**
```
J,K → [Master FF] → [Slave FF] → Q
        (CLK=1)      (CLK=0)
```

**Advantage:** Race-around condition eliminate ho jati hai.
**Disadvantage:** Output clock ke falling edge par aata hai (delay), setup time issues.

---

## ⏱️ 6. Race-Around Condition & Timing (Extra)

### 6.1 Race-Around Condition

**Definition:** JK flip-flop mein jab J=K=1 (toggle mode) ho aur clock pulse wide ho, toh output clock pulse ke duration mein multiple times toggle kar sakta hai. Isse final state unpredictable ho jata hai.

**Condition:** \(T_{clock} > t_{propagation}\) (clock pulse propagation delay se zyada wide ho).

**Solution:**
1.  **Master-Slave Flip-Flop:** Two-stage configuration.
2.  **Edge-Triggered Flip-Flop:** Narrow clock pulse.
3.  **Restricted Clock Pulse:** Clock pulse width < propagation delay.

### 6.2 Timing Parameters

| Parameter | Definition |
| :--- | :--- |
| **Setup Time (\(t_{su}\))** | Data input clock edge se pehle stable hona chahiye (minimum time). |
| **Hold Time (\(t_h\))** | Data input clock edge ke baad stable rehna chahiye (minimum time). |
| **Propagation Delay (\(t_{pd}\))** | Clock edge se output change hone tak ka time. |
| **Clock Pulse Width** | Clock high/low duration. |

**Setup + Hold Violation:** Agar data setup/hold time ke andar change ho, toh **metastability** aa sakti hai (output undefined).

---

## ⚖️ 7. Latch vs Flip-Flop (Exam Important)

| Feature | Latch | Flip-Flop |
| :--- | :--- | :--- |
| **Triggering** | Level-sensitive | Edge-triggered |
| **Clock** | Enable signal (level) | Clock edge (rising/falling) |
| **Transparency** | Enabled hone tak transparent | Sirf edge par change |
| **Speed** | Faster (no clock wait) | Slower (clock edge wait) |
| **Glitch Sensitivity** | High (level-sensitive) | Low (edge-triggered) |
| **Timing** | Asynchronous challenges | Synchronous, predictable |
| **Use Case** | Data sampling, temporary storage | Registers, counters, state machines |
| **Power** | Lower (no clock) | Higher (clock distribution) |
| **Complexity** | Simple | More complex |

> [!TIP]
> **Exam Answer:** "Latches are level-sensitive and transparent while enabled, whereas flip-flops are edge-triggered and change state only at clock edges. Flip-flops are preferred in synchronous systems for predictable timing."

---

## 📝 8. Summary, Cheat Sheet & Q&A

### 8.1 Summary
*   **Sequential Circuits:** Output = f(current inputs, past states). Memory elements (latches/flip-flops) use karte hain.
*   **Latch:** Level-sensitive, no clock, bistable multivibrator. Types: SR, Gated SR, D, Gated D, JK, T.
*   **SR Latch:** S=1 set, R=1 reset, S=R=1 invalid.
*   **Gated SR Latch:** Enable signal se control.
*   **D Latch:** Single data input, transparent when enabled.
*   **JK Latch:** Invalid state solve (toggle mode).
*   **T Latch:** JK with J=K=T (toggle).
*   **Flip-Flop:** Edge-triggered, clock-controlled. Types: SR, JK, D, T.
*   **JK Flip-Flop:** Most versatile (Hold, Reset, Set, Toggle).
*   **D Flip-Flop:** Q = D at clock edge (delay element).
*   **T Flip-Flop:** Toggle at clock edge (frequency divider).
*   **Master-Slave:** Race-around solution (two-stage).
*   **Timing:** Setup time, Hold time, Propagation delay.

### 8.2 Cheat Sheet

```markdown
| Element | Trigger | Inputs | Key Feature |
|---------|---------|--------|-------------|
| SR Latch | Level | S, R | Invalid at S=R=1 |
| Gated SR | Level + E | S, R, E | Enable control |
| D Latch | Level + E | D, E | Transparent |
| JK Latch | Level | J, K | Toggle at J=K=1 |
| T Latch | Level | T | Toggle at T=1 |
| SR FF | Edge | S, R | Invalid at S=R=1 |
| JK FF | Edge | J, K | Most versatile |
| D FF | Edge | D | Q=D (delay) |
| T FF | Edge | T | Toggle (divider) |

| Flip-Flop | Characteristic Equation |
|-----------|------------------------|
| SR | Q(n+1) = S + R'Q(n) |
| JK | Q(n+1) = JQ' + K'Q |
| D | Q(n+1) = D |
| T | Q(n+1) = T ⊕ Q |
```

### 8.3 Self-Assessment Questions (PDF Answers - jahan tak available hain)
*Note: PDF mein SAQs ke answers cut hain, par yahan standard answers diye hain.*

1.  **What is a latch?** A bistable multivibrator that stores 1 bit, level-sensitive.
2.  **Difference between latch and flip-flop?** Latch is level-sensitive, flip-flop is edge-triggered.
3.  **SR latch invalid state?** S=1, R=1.
4.  **D latch output when E=1?** Q = D.
5.  **JK latch toggle condition?** J=1, K=1.
6.  **T latch function?** Toggle when T=1.
7.  **What is a flip-flop?** Edge-triggered 1-bit memory element.
8.  **JK flip-flop characteristic equation?** Q(n+1) = JQ'(n) + K'Q(n).
9.  **D flip-flop use?** Data storage, delay element.
10. **T flip-flop use?** Counters, frequency dividers.

### 8.4 Terminal Questions (Hints)
1.  **Explain SR latch with truth table and circuit diagram.** (Refer Section 3.1)
2.  **Explain Gated SR latch.** (Refer Section 3.2)
3.  **Explain D latch and Gated D latch.** (Refer Sections 3.3, 3.4)
4.  **Explain JK latch.** (Refer Section 3.5)
5.  **Explain T latch.** (Refer Section 3.6)
6.  **What are the advantages and drawbacks of latches?** (Refer Section 3.7)
7.  **Explain flip-flops (SR, JK, D, T) with truth tables.** (Refer Section 4)
8.  **Differentiate between latch and flip-flop.** (Refer Section 7)
9.  **What is race-around condition? How is it solved?** (Refer Section 6.1, 5)
10. **Explain Master-Slave flip-flop.** (Refer Section 5)

### 8.5 Extra Practice Questions (Exam Special)
1.  Convert a JK flip-flop to a D flip-flop.
2.  Convert an SR flip-flop to a T flip-flop.
3.  Draw the timing diagram for a negative edge-triggered JK flip-flop.
4.  What is the difference between a gated latch and a flip-flop?
5.  Explain setup time and hold time with a diagram.
6.  How many flip-flops are required to build a 4-bit counter?
7.  What is metastability? When does it occur?

---
> **💡 Bhai ka Gyan:** Exam mein **SR Latch (truth table + invalid state)**, **Gated SR/D Latch**, **JK Latch (toggle mode)**, aur **Flip-Flops (SR, JK, D, T) ke truth tables + characteristic equations** ke questions pakke aate hain. **Latch vs Flip-Flop** ka comparison aur **Master-Slave Flip-Flop (race-around solution)** bhi important hai. JK Flip-Flop sabse versatile hai, iske excitation table zarur yaad rakhna. All the best! 🚀

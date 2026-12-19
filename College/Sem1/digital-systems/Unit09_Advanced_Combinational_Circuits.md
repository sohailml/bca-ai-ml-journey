# 🔢 Fundamentals of Computers & Digital Systems - Unit 9: Advanced Combinational Circuits

> **Course:** BCA - Semester 1  
> **Topic:** Encoder, Decoder, Multiplexer (MUX), Demultiplexer (DEMUX), Code Converter

---

## 📑 Table of Contents
1. [Introduction & Objectives](#-1-introduction--objectives)
2. [Encoder (Complete)](#-2-encoder-complete)
3. [Decoder (Complete)](#-3-decoder-complete)
4. [Multiplexer - MUX (Missing in PDF, Complete)](#-4-multiplexer---mux-missing-in-pdf-complete)
5. [Demultiplexer - DEMUX (Missing in PDF, Complete)](#-5-demultiplexer---demux-missing-in-pdf-complete)
6. [Code Converter (Missing in PDF, Complete)](#-6-code-converter-missing-in-pdf-complete)
7. [Extra Exam Topics](#-7-extra-exam-topics)
8. [Summary, Cheat Sheet & Q&A](#-8-summary-cheat-sheet--qa)

---

## 📌 1. Introduction & Objectives

Advanced combinational circuits digital logic ke fundamental principles ko extend karke complex operations perform karte hain. Ye binary information ko **encode, decode, select, route, aur convert** karte hain.

**5 Main Circuits:**
1.  **Encoder:** Multiple inputs → Fewer coded outputs.
2.  **Decoder:** Coded input → Multiple outputs (inverse of encoder).
3.  **Multiplexer (MUX):** Many inputs → 1 output (data selector).
4.  **Demultiplexer (DEMUX):** 1 input → Many outputs (inverse of MUX).
5.  **Code Converter:** One code format → Another code format (e.g., Binary ↔ Gray).

**Learning Objectives:**
*   Encoder ke consolidation concept ko describe karna.
*   Decoder circuit implement karna specific decoding function ke liye.
*   MUX ka practical digital circuit mein use demonstrate karna.
*   DEMUX ka single input ko multiple outputs mein distribute karna.
*   Code converter se one binary code to another conversion execute karna.

---

## 🔢 2. Encoder (Complete)

**Definition:** Encoder ek combinational circuit hai jo **multiple input lines** ko **fewer coded output lines** mein convert karta hai. Ye encoded representation deta hai ki kaunsi input line active hai.

**Formula:** \(2^n\) input lines → \(n\) output lines

*   **Input Lines:** Multiple inputs, par **sirf ek input at a time active** hota hai (1).
*   **Output Lines:** Fewer outputs, jo active input line ka binary code dete hain.

### 2.1 4:2 Encoder (PDF)

**Inputs:** Y3, Y2, Y1, Y0 (4 lines)
**Outputs:** A1, A0 (2 lines)

**Truth Table:**

| Y3 | Y2 | Y1 | Y0 | A1 | A0 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 | 1 |

**Boolean Expressions (PDF):**
*   \(A_1 = Y_3 + Y_2\)
*   \(A_0 = Y_3 + Y_1\)

**Circuit Diagram:**
*   **A1 (MSB):** OR gate with inputs Y3, Y2.
*   **A0 (LSB):** OR gate with inputs Y3, Y1.
*   **Note:** Y3 dono OR gates mein jata hai kyunki uska binary code '11' hai.
*   **Y0 connected nahi hai** kyunki jab Y0=1, toh A1=0, A0=0 ('00').

### 2.2 8:3 Encoder (PDF)

**Inputs:** Y7, Y6, Y5, Y4, Y3, Y2, Y1, Y0 (8 lines)
**Outputs:** A2, A1, A0 (3 lines)

**Truth Table (PDF):**
| Active Input | A2 | A1 | A0 |
| :--- | :--- | :--- | :--- |
| Y0 = 1 | 0 | 0 | 0 |
| Y1 = 1 | 0 | 0 | 1 |
| Y2 = 1 | 0 | 1 | 0 |
| Y3 = 1 | 0 | 1 | 1 |
| Y4 = 1 | 1 | 0 | 0 |
| Y5 = 1 | 1 | 0 | 1 |
| Y6 = 1 | 1 | 1 | 0 |
| Y7 = 1 | 1 | 1 | 1 |

**Boolean Expressions (PDF):**
*   \(A_2 = Y_7 + Y_6 + Y_5 + Y_4\)
*   \(A_1 = Y_7 + Y_6 + Y_3 + Y_2\)
*   \(A_0 = Y_7 + Y_5 + Y_3 + Y_1\)

**Circuit Diagram:** 3 OR gates, jisme inputs upar wali expressions ke according connect hote hain.

### 2.3 Advantages of Encoder (PDF ke 5 Points)

| # | Advantage | Explanation |
| :--- | :--- | :--- |
| **1** | **Data Simplification** | Multiple data lines ko compact coded format mein reduce karta hai. |
| **2** | **Efficiency** | Kam wires/channels chahiye → cost savings, efficient transmission. |
| **3** | **Standardization** | Signals ko standardize karta hai taaki different systems mein consistently interpret ho sake. |
| **4** | **Space-saving** | Circuit boards/chip designs par connections aur circuits minimize ho jate hain. |
| **5** | **Facilitate Digital Processing** | Computers aur electronic instruments mein digital processing ke liye inputs convert karta hai. |

### 2.4 Drawbacks/Limitations of Encoder (PDF ke 5 Points)

| # | Drawback | Explanation |
| :--- | :--- | :--- |
| **1** | **Ambiguity** | Agar multiple inputs simultaneously active ho jayein, toh encoding ambiguous ho jati hai (additional circuitry chahiye). |
| **2** | **Error Handling** | Built-in error detection/correction nahi hai. Data integrity critical systems mein limitation. |
| **3** | **Dependency on Inputs** | Input signals expected form mein hone chahiye. Noisy/incorrect inputs → compromised output. |
| **4** | **Power Consumption** | Lines kam hoti hain par encoding process mein extra power consume ho sakti hai. |
| **5** | **Latency** | Encoding process mein small latency aati hai (real-time systems mein concern). |

> [!IMPORTANT]
> **Extra Exam Topic - Priority Encoder:** Simple encoder ki ambiguity ko solve karne ke liye **Priority Encoder** use hota hai. Isme multiple inputs active hone par **highest priority** wala input encode hota hai. Isme ek **valid bit (V)** bhi hota hai jo batata hai ki koi input active hai ya nahi.

---

## 🔄 3. Decoder (Complete)

**Definition:** Decoder ek combinational circuit hai jo **coded input signals** ko **multiple output lines** mein convert karta hai. Ye **encoder ka inverse** hai.

**Formula:** \(n\) input lines → \(2^n\) output lines

*   **Input Lines:** Binary number (encoded format, e.g., BCD 8421).
*   **Output Lines:** Multiple outputs, jisme **sirf ek output active** hota hai (input code ke corresponding).
*   **Decoding Process:** Input binary code decide karta hai kaunsi single output line activate hogi.

### 3.1 2:4 Decoder with Enable Pin (PDF)

**Inputs:** A1, A0 (2 binary inputs), E (Enable pin)
**Outputs:** Y3, Y2, Y1, Y0 (4 outputs)

**Enable Pin (E):**
*   **E = 1 (Active):** Decoder operates normally.
*   **E = 0 (Inactive):** Saare outputs inactive (logic low) ho jate hain, input regardless.

**Truth Table (Standard - PDF mein missing):**

| E | A1 | A0 | Y3 | Y2 | Y1 | Y0 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 0 | X | X | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1 | 0 | 1 | 0 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 |

**Boolean Expressions:**
*   \(Y_0 = E \cdot A_1' \cdot A_0'\)
*   \(Y_1 = E \cdot A_1' \cdot A_0\)
*   \(Y_2 = E \cdot A_1 \cdot A_0'\)
*   \(Y_3 = E \cdot A_1 \cdot A_0\)

**Working:** Har output ek AND gate se banta hai jo Enable aur specific input combination ko check karta hai.

### 3.2 3:8 Decoder (Extra Exam Topic)

**Inputs:** A2, A1, A0 (3 lines)
**Outputs:** Y7 to Y0 (8 lines)

**Boolean Expressions:**
*   \(Y_0 = A_2'A_1'A_0'\)
*   \(Y_1 = A_2'A_1'A_0\)
*   \(Y_2 = A_2'A_1A_0'\)
*   \(Y_3 = A_2'A_1A_0\)
*   \(Y_4 = A_2A_1'A_0'\)
*   \(Y_5 = A_2A_1'A_0\)
*   \(Y_6 = A_2A_1A_0'\)
*   \(Y_7 = A_2A_1A_0\)

**Rule:** Har output ke liye ek AND gate (3 inputs) + NOT gates (jahan complement chahiye).

### 3.3 Advantages of Decoder (PDF mein missing)

| # | Advantage | Explanation |
| :--- | :--- | :--- |
| **1** | **Data Expansion** | Encoded data ko original form mein expand karta hai. |
| **2** | **Memory Address Decoding** | Binary address se specific memory location access karna. |
| **3** | **Control Signals** | Multiple devices mein se ek ko select karna (chip select). |
| **4** | **Simple Design** | AND gates + NOT gates se easily implement. |
| **5** | **Multiple Applications** | Display drivers, demultiplexing, instruction decoding. |

### 3.4 Limitations of Decoder (PDF mein missing)

| # | Limitation | Explanation |
| :--- | :--- | :--- |
| **1** | **Output Lines Exponential** | n inputs → 2^n outputs (output lines bahut zyada ho jati hain). |
| **2** | **Hardware Complexity** | Large decoders mein bahut saare gates chahiye. |
| **3** | **Only One Output Active** | Ek samay par sirf ek output active hota hai. |
| **4** | **Enable Pin Dependency** | Enable pin inactive hone par decoder kaam nahi karta. |
| **5** | **Fan-out Issues** | Input lines ko multiple gates drive karna padta hai (fan-out load). |

> [!NOTE]
> **Extra Exam Topic - Decoder as DEMUX:** Decoder ko DEMUX ki tarah use kiya ja sakta hai. Agar Enable pin ko data input ki tarah treat karein aur select lines ko address lines, toh decoder DEMUX ban jata hai.

---

## 🎛️ 4. Multiplexer - MUX (Missing in PDF, Complete)

> [!WARNING]
> PDF mein ye section cut ho gaya tha. Ye standard exam content hai.

**Definition:** Multiplexer (MUX) ek combinational circuit hai jo **multiple input signals** mein se **ek input select** karke single output line par pass karta hai. Ise **Data Selector** bhi kehte hain.

**Formula:** \(2^n\) input lines, \(n\) select lines, 1 output line

*   **Select Lines:** Control inputs jo decide karte hain kaunsa input output se connect hoga.
*   **Output:** Selected input ka value.

### 4.1 Basic Operation

*   Select lines ka binary combination decide karta hai kaunsa input select hoga.
*   Example: 4:1 MUX mein 2 select lines (S1, S0). 
    *   S1S0 = 00 → I0 selected
    *   S1S0 = 01 → I1 selected
    *   S1S0 = 10 → I2 selected
    *   S1S0 = 11 → I3 selected

### 4.2 Types of Multiplexers

#### 2:1 Multiplexer
**Inputs:** I0, I1 (2 data inputs), S (1 select line)
**Output:** Y

**Boolean Expression:** \(Y = S'I_0 + SI_1\)

**Circuit:** 2 AND gates + 1 OR gate + 1 NOT gate.

**Truth Table:**
| S | Y |
| :--- | :--- |
| 0 | I0 |
| 1 | I1 |

#### 4:1 Multiplexer
**Inputs:** I0, I1, I2, I3 (4 data inputs), S1, S0 (2 select lines)
**Output:** Y

**Boolean Expression:** \(Y = S_1'S_0'I_0 + S_1'S_0I_1 + S_1S_0'I_2 + S_1S_0I_3\)

**Circuit:** 4 AND gates (3 inputs each) + 1 OR gate (4 inputs) + NOT gates.

**Truth Table:**
| S1 | S0 | Y |
| :--- | :--- | :--- |
| 0 | 0 | I0 |
| 0 | 1 | I1 |
| 1 | 0 | I2 |
| 1 | 1 | I3 |

#### 8:1 Multiplexer (n:1 General)
**Inputs:** I0 to I7 (8 data inputs), S2, S1, S0 (3 select lines)
**Output:** Y

**Boolean Expression:** \(Y = \sum m_i I_i\) (jahan \(m_i\) select lines ke minterms hain)

### 4.3 Applications of Multiplexers

| # | Application | Description |
| :--- | :--- | :--- |
| **1** | **Data Routing** | Multiple sources se ek destination tak data bhejna. |
| **2** | **Telecommunications** | Multiple signals ek single line par transmit karna (TDM). |
| **3** | **Memory Addressing** | Memory chips mein address select karna. |
| **4** | **Parallel to Serial Conversion** | Parallel data ko serial form mein convert karna. |
| **5** | **Function Generator** | MUX ko Boolean function implement karne ke liye use karna (inputs ko 0/1/Variable se connect karke). |
| **6** | **Display Control** | Multiple displays mein se ek select karna. |
| **7** | **Arithmetic Logic Units** | ALU mein operand selection. |

> [!IMPORTANT]
> **Extra Exam Topic - MUX as Function Generator:** 4:1 MUX se koi bhi 2-variable Boolean function implement kiya ja sakta hai. Inputs (I0-I3) ko 0, 1, ya variable (A, A') se connect karke. 8:1 MUX se 3-variable function.

---

## 🔀 5. Demultiplexer - DEMUX (Missing in PDF, Complete)

> [!WARNING]
> PDF mein ye section cut ho gaya tha. Ye standard exam content hai.

**Definition:** Demultiplexer (DEMUX) ek combinational circuit hai jo **ek input signal** ko **multiple output lines** mein distribute karta hai. Ye **MUX ka inverse** hai.

**Formula:** 1 input line, \(n\) select lines, \(2^n\) output lines

*   **Input:** Data input (D)
*   **Select Lines:** Decide karte hain kaunsa output line active hoga.
*   **Outputs:** Multiple outputs, jisme sirf selected output data receive karta hai.

### 5.1 Basic Operation

*   Select lines ka binary combination decide karta hai kaunsa output data receive karega.
*   Example: 1:4 DEMUX mein 2 select lines (S1, S0).
    *   S1S0 = 00 → Y0 = D
    *   S1S0 = 01 → Y1 = D
    *   S1S0 = 10 → Y2 = D
    *   S1S0 = 11 → Y3 = D

### 5.2 Types of Demultiplexers

#### 1:2 Demultiplexer
**Input:** D (1 data input), S (1 select line)
**Outputs:** Y0, Y1 (2 outputs)

**Boolean Expressions:**
*   \(Y_0 = S' \cdot D\)
*   \(Y_1 = S \cdot D\)

**Circuit:** 2 AND gates + 1 NOT gate.

**Truth Table:**
| S | Y0 | Y1 |
| :--- | :--- | :--- |
| 0 | D | 0 |
| 1 | 0 | D |

#### 1:4 Demultiplexer
**Input:** D (1 data input), S1, S0 (2 select lines)
**Outputs:** Y0, Y1, Y2, Y3 (4 outputs)

**Boolean Expressions:**
*   \(Y_0 = S_1'S_0' \cdot D\)
*   \(Y_1 = S_1'S_0 \cdot D\)
*   \(Y_2 = S_1S_0' \cdot D\)
*   \(Y_3 = S_1S_0 \cdot D\)

**Circuit:** 4 AND gates (3 inputs each) + NOT gates.

### 5.3 Applications of DEMUX

| # | Application | Description |
| :--- | :--- | :--- |
| **1** | **Data Distribution** | Ek source se multiple destinations tak data bhejna. |
| **2** | **Communication Systems** | Receiver side par signal ko appropriate device tak route karna. |
| **3** | **Memory Decoding** | Memory chips mein chip select signals generate karna. |
| **4** | **Serial to Parallel Conversion** | Serial data ko parallel form mein convert karna. |
| **5** | **Display Multiplexing** | Multiple displays ko control karna. |
| **6** | **Data Demultiplexing** | Time-division multiplexed signals ko separate karna. |
| **7** | **Logic Function Implementation** | DEMUX ko decoder ki tarah use karke Boolean functions implement karna. |

---

## 🔄 6. Code Converter (Missing in PDF, Complete)

> [!WARNING]
> PDF mein ye section cut ho gaya tha. Ye standard exam content hai.

**Definition:** Code Converter ek combinational circuit hai jo **ek binary code format ko doosre format** mein convert karta hai.

**Common Examples:**
*   Binary ↔ Gray Code
*   BCD ↔ Binary
*   Binary ↔ Excess-3

### 6.1 Binary to Gray Code Converter

**Rule:** Gray code mein consecutive numbers sirf 1 bit differ karte hain.

**Conversion Formula:**
*   **MSB (Gray):** Same as Binary MSB
*   **Other bits:** \(G_i = B_{i+1} \oplus B_i\) (XOR of adjacent binary bits)

**Example (4-bit):**
Binary: B3 B2 B1 B0
Gray: G3 = B3, G2 = B3⊕B2, G1 = B2⊕B1, G0 = B1⊕B0

**Truth Table (3-bit example):**

| Binary (B2 B1 B0) | Gray (G2 G1 G0) |
| :--- | :--- |
| 000 | 000 |
| 001 | 001 |
| 010 | 011 |
| 011 | 010 |
| 100 | 110 |
| 101 | 111 |
| 110 | 101 |
| 111 | 100 |

**Circuit:** XOR gates se implement hota hai.
*   G2 = B2 (direct)
*   G1 = B2 ⊕ B1
*   G0 = B1 ⊕ B0

### 6.2 Gray to Binary Code Converter

**Rule:** Gray code ko binary mein convert karna.

**Conversion Formula:**
*   **MSB (Binary):** Same as Gray MSB
*   **Other bits:** \(B_i = B_{i+1} \oplus G_i\) (XOR of previous binary bit and current gray bit)

**Example (4-bit):**
Gray: G3 G2 G1 G0
Binary: B3 = G3, B2 = B3⊕G2, B1 = B2⊕G1, B0 = B1⊕G0

**Truth Table (3-bit example):**

| Gray (G2 G1 G0) | Binary (B2 B1 B0) |
| :--- | :--- |
| 000 | 000 |
| 001 | 001 |
| 011 | 010 |
| 010 | 011 |
| 110 | 100 |
| 111 | 101 |
| 101 | 110 |
| 100 | 111 |

**Circuit:** XOR gates se implement hota hai.
*   B2 = G2 (direct)
*   B1 = B2 ⊕ G1
*   B0 = B1 ⊕ G0

### 6.3 Applications of Code Converters
1.  **Digital Displays:** BCD to 7-segment display.
2.  **Communication:** Different coding standards ke beech interface.
3.  **Error Detection:** Gray code (single-bit error detection).
4.  **Analog-to-Digital Converters:** BCD to binary conversion.
5.  **Digital Watches & Calculators:** BCD to binary operations.

---

## 📊 7. Extra Exam Topics

> [!IMPORTANT]
> Ye topics PDF mein nahi hain, par exams mein pakke aate hain.

### 7.1 Comparison Table: Encoder vs Decoder

| Feature | Encoder | Decoder |
| :--- | :--- | :--- |
| **Function** | Multiple inputs → Coded output | Coded input → Multiple outputs |
| **Direction** | Compression | Expansion |
| **Inputs** | 2^n | n |
| **Outputs** | n | 2^n |
| **Active Lines** | One input active at a time | One output active at a time |
| **Example** | 4:2, 8:3 | 2:4, 3:8 |
| **Inverse** | Decoder | Encoder |

### 7.2 Comparison Table: MUX vs DEMUX

| Feature | Multiplexer (MUX) | Demultiplexer (DEMUX) |
| :--- | :--- | :--- |
| **Function** | Many inputs → 1 output | 1 input → Many outputs |
| **Also Called** | Data Selector | Data Distributor |
| **Inputs** | 2^n data + n select | 1 data + n select |
| **Outputs** | 1 | 2^n |
| **Direction** | Parallel to Serial | Serial to Parallel |
| **Example** | 2:1, 4:1 | 1:2, 1:4 |
| **Inverse** | DEMUX | MUX |

### 7.3 Priority Encoder (Exam Special)
*   **Problem:** Simple encoder mein multiple inputs active hone par ambiguity.
*   **Solution:** Priority Encoder mein highest priority input encode hota hai.
*   **Example:** 4:2 Priority Encoder mein Y3 > Y2 > Y1 > Y0 priority.
*   **Valid Bit (V):** Batata hai ki koi input active hai ya nahi.

### 7.4 MUX as Function Generator
*   **4:1 MUX** → 2-variable Boolean function (inputs = 0, 1, A, A', B, B')
*   **8:1 MUX** → 3-variable Boolean function
*   **Rule:** MUX ke inputs ko truth table ke according connect karo.

### 7.5 Cascading MUX / Decoder
*   **MUX Cascading:** 4:1 MUX se 8:1 MUX banaya ja sakta hai (2×4:1 + 1×2:1).
*   **Decoder Cascading:** 2:4 decoders se 3:8 decoder banaya ja sakta hai (2×2:4 + 1×1:2).

### 7.6 BCD to 7-Segment Decoder
*   **Input:** BCD (4-bit)
*   **Output:** 7-segment display (a-g)
*   **IC:** 7447 (Common Anode), 7448 (Common Cathode)

---

## 📝 8. Summary, Cheat Sheet & Q&A

### 8.1 Summary
*   **Encoder:** 2^n inputs → n outputs. 4:2 (A1=Y3+Y2, A0=Y3+Y1), 8:3. Ambiguity limitation.
*   **Decoder:** n inputs → 2^n outputs. 2:4 with Enable pin. Inverse of encoder.
*   **MUX:** 2^n inputs + n select → 1 output. Data selector. 2:1, 4:1, n:1.
*   **DEMUX:** 1 input + n select → 2^n outputs. Data distributor. 1:2, 1:4.
*   **Code Converter:** Binary ↔ Gray. XOR gates based.
*   **Priority Encoder:** Multiple active inputs mein highest priority encode karta hai.

### 8.2 Cheat Sheet

```markdown
| Circuit | Formula | Example | Function |
|---------|---------|---------|----------|
| Encoder | 2^n → n | 4:2 | Compress |
| Decoder | n → 2^n | 2:4 | Expand |
| MUX | 2^n + n → 1 | 4:1 | Select |
| DEMUX | 1 + n → 2^n | 1:4 | Distribute |
| Code Converter | N bits → N bits | Binary→Gray | Convert |

| Key Expression |
|----------------|
| 4:2 Encoder: A1=Y3+Y2, A0=Y3+Y1 |
| 2:4 Decoder: Y0=E·A1'·A0' |
| 4:1 MUX: Y=S1'S0'I0 + S1'S0I1 + S1S0'I2 + S1S0I3 |
| 1:4 DEMUX: Y0=S1'S0'·D |
| Binary→Gray: G_i = B_{i+1} ⊕ B_i |
| Gray→Binary: B_i = B_{i+1} ⊕ G_i |
```

### 8.3 Self-Assessment Questions (PDF Answers)

1.  **What is the main function of an encoder?** (c) To compress multiple inputs into a smaller number of outputs.
2.  **What would be the typical output of an encoder with 8 input lines?** (b) 3 output lines (2^3 = 8).
3.  **What is the formula for encoder input/output?** \(2^n\) inputs → n outputs.
4.  **Decoder is the inverse of encoder. (True/False)** True.
5.  **A 2:4 decoder has how many outputs?** 4.
6.  **What is the role of Enable pin in decoder?** Active hone par decoder operate karta hai, inactive hone par saare outputs low.
7.  **MUX is also known as?** Data Selector.
8.  **DEMUX is also known as?** Data Distributor.
9.  **Which code has consecutive numbers differing by 1 bit?** Gray Code.
10. **Binary to Gray conversion uses which gate?** XOR gate.

### 8.4 Terminal Questions (Hints)
1.  **Explain Encoder with 4:2 example.** (Refer Section 2.1)
2.  **Explain Decoder with 2:4 example and Enable pin.** (Refer Section 3.1)
3.  **What are the advantages and limitations of Encoder/Decoder?** (Refer Sections 2.3, 2.4, 3.3, 3.4)
4.  **Explain Multiplexer with 4:1 example.** (Refer Section 4.2)
5.  **Explain Demultiplexer with 1:4 example.** (Refer Section 5.2)
6.  **Explain Binary to Gray Code Converter.** (Refer Section 6.1)
7.  **Differentiate between MUX and DEMUX.** (Refer Section 7.2)

### 8.5 Extra Practice Questions (Exam Special)
1.  Design a 4:2 Priority Encoder with valid bit.
2.  Implement a 3-variable Boolean function using 8:1 MUX.
3.  How can you convert a 2:4 decoder into a 1:4 DEMUX?
4.  What is the difference between Encoder and Priority Encoder?
5.  Draw the truth table and circuit for Gray to Binary converter (3-bit).
6.  How many 2:1 MUX are required to build an 8:1 MUX?
7.  What is the role of select lines in MUX and DEMUX?

---
> **💡 Bhai ka Gyan:** Exam mein **Encoder (4:2/8:3) aur Decoder (2:4 with Enable)**, **MUX (4:1) aur DEMUX (1:4)** ke truth tables aur Boolean expressions pakke aate hain. **Binary ↔ Gray conversion** (XOR gates) bhi important hai. Priority Encoder aur MUX as function generator extra practice kar lena. Encoder vs Decoder aur MUX vs DEMUX ka comparison table yaad rakhna. All the best! 🚀

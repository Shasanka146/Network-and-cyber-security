## 1. Title

**Implementation of Caesar Cipher Technique for Encryption and Decryption of Text Using Python.**

## 2. Introduction

Caesar Cipher is one of the simplest and oldest encryption techniques in the field of cryptography. It is a substitution cipher in which each alphabet in the original message (plaintext) is replaced by another alphabet according to a fixed shifting value.

The technique is named after Julius Caesar, who historically used it to communicate with his military officials.

In Caesar Cipher, each letter is shifted by a specific number of positions in the English alphabet. For example, when the secret key is 3, each letter is shifted three positions forward.

| Plaintext | Ciphertext |
|:---:|:---:|
| A | D |
| B | E |
| C | F |
| D | G |
| E | H |

The same key is used for both encryption and decryption, making Caesar Cipher a symmetric encryption technique.

### 2.1 Encryption Formula

\[
C = (P + K) \mod 26
\]

### 2.2 Decryption Formula

\[
P = (C - K) \mod 26
\]

**Where:**
- C = Ciphertext (encrypted message)
- P = Plaintext (original message)
- K = Secret key (number of positions to shift)
- mod 26 = Modulo operation representing the 26 English alphabets.

## 3. Objectives

The main objectives of this experiment are:

- To understand the fundamental concepts of cryptography.
- To study the working principle of Caesar Cipher.
- To implement encryption and decryption using Python.
- To understand character manipulation using ASCII values.
- To learn the use of built-in Python functions such as `ord()` and `chr()`.
- To understand how a secret key controls the encryption and decryption process.

## 4. Advantages of Caesar Cipher

1. **Simple Implementation:** It is easy to understand and implement using basic programming concepts.
2. **Fast Execution:** Encryption and decryption require minimal computational resources.
3. **Easy to Learn:** It helps beginners understand fundamental cryptographic concepts.
4. **Low Resource Requirement:** It does not require complex algorithms or specialized hardware.
5. **Educational Value:** It provides a basic understanding of substitution ciphers and encryption techniques.

## 5. Applications of Caesar Cipher

1. **Educational Purposes:** Used to introduce students to basic cryptography concepts.
2. **Programming Practice:** Helps beginners practice loops, conditional statements, functions, and mathematical operations.
3. **Basic Message Encoding:** Can be used to encode simple messages for demonstration purposes.
4. **Cryptography Demonstration:** Helps explain substitution-based encryption techniques.
5. **Historical Significance:** Demonstrates one of the earliest known encryption methods used in historical communication.

## 6. Implementation Using Python
[View code](caesar_cipher.py) 
## 1. Title

**Implementation of Polyalphabetic Cipher Technique for Encryption and Decryption of Text Using Python.**

## 2. Introduction

A Polyalphabetic Cipher is a substitution cipher that uses multiple alphabet substitutions during encryption. Unlike the Caesar Cipher, which uses a fixed shift for every letter, a polyalphabetic cipher uses a secret key containing different shifting values.

The key characters are repeated cyclically. Each plaintext letter is shifted according to the corresponding key letter. This produces different substitutions for repeated plaintext letters and makes the cipher more secure than a simple Caesar Cipher.

For example, if the plaintext is `HELLO` and the key is `KEY`, the shifts are 10, 4, 24, 10, and 4.

| Plaintext | H | E | L | L | O |
|:---:|:---:|:---:|:---:|:---:|:---:|
| Key | K | E | Y | K | E |
| Shift | 10 | 4 | 24 | 10 | 4 |
| Ciphertext | R | I | J | V | S |

The key does not advance for spaces or other non-alphabetic characters.

### 2.1 Encryption Formula

\[
C = (P + K) \mod 26
\]

### 2.2 Decryption Formula

\[
P = (C - K) \mod 26
\]

**Where:**
- C = Ciphertext character
- P = Plaintext character
- K = Key character shift
- 0 = A and 25 = Z
- mod 26 = modulo operation for the 26 English alphabets

## 3. Objectives

The main objectives of this experiment are:

- To understand the concept of polyalphabetic substitution ciphers.
- To study the role of a repeating key in encryption.
- To implement encryption and decryption using Python.
- To understand character manipulation using ASCII values.
- To learn the use of built-in functions such as `ord()`, `chr()`, `upper()`, `isalpha()`, and `len()`.
- To understand how multiple shifts improve security compared with a Caesar Cipher.

##  Example

Using plaintext `ATTACK AT DAWN` and key `LEMON`:

| Plaintext | ATTACK AT DAWN |
|:---|:---|
| Key | LEMONL EM ONLE |
| Ciphertext | LXFOPV EF RNHR |

Encryption and decryption use the same key. Therefore, this cipher is a symmetric encryption technique.

##  Implementation Using Python

[View code](polyalphabetic.py)
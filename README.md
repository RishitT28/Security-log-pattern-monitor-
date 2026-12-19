
# Security Log Pattern Monitor

## Pattern Monitoring in Security Logs

A cybersecurity tool monitors system logs to detect suspicious or previously unseen character patterns in commands entered by users.

Your task is to implement a function that analyzes a given command log string and extracts all distinct 3-character sequences that:

1. Contain all unique characters (i.e., no character repeats within the 3-character substring).
2. Have not appeared before, regardless of case (i.e., 'AbC' and 'abc' are considered the same pattern and should only be included once).

This helps identify potentially new or obfuscated access attempts that differ slightly from previously seen ones.

### Input
A single string log representing the command sequence.

### Output
A list of 3-character substrings that satisfy the above conditions, in the order they appear.

### Example

**Input:**
```python
"AbCxyZabe"
```

**Output:**
```python
['ABC', 'bCx', 'Cxy', 'xyZ', 'yZa', 'Zab']
```

---

## 3. Frequency Mapping of Valid Patterns

After extracting all valid 3-character patterns (as per Question 1), create a dictionary showing the frequency of each lowercased pattern's occurrence in the input string.

This will help identify which sequences appear most frequently, even if repeated in different cases.

### Example

**Input:**
```python
"AbCxyZabcABc"
```

**Output:**
```python
{'abc': 2, 'bex': 1, 'cxy': 1, 'xyz': 1, 'yza': 1, 'zab': 1}
```

---

## 4. Suspicious Pattern Detector (Digit or Symbol Involvement)

Enhance your program to flag suspicious 3-character patterns that include:

- Any digit (0-9).
- Any non-alphabetic character (like #, $, @, etc.).

Return a set of such suspicious patterns.

### Example

**Input:**
```python
"aB3c$Df@xy"
```

**Output:**
```python
{'B3c', 'c$D', 'f@x'}
```

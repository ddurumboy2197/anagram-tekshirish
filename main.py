def anagram_tekshirish(s1, s2):
    return sorted(s1) == sorted(s2)

# Dastur ishlashi uchun misol:
print(anagram_tekshirish("listen", "silent"))  # True
print(anagram_tekshirish("hello", "world"))  # False
```

```python
def anagram_tekshirish(s1, s2):
    if len(s1) != len(s2):
        return False
    s1_counter = {}
    s2_counter = {}
    for harf in s1:
        s1_counter[harf] = s1_counter.get(harf, 0) + 1
    for harf in s2:
        s2_counter[harf] = s2_counter.get(harf, 0) + 1
    return s1_counter == s2_counter

# Dastur ishlashi uchun misol:
print(anagram_tekshirish("listen", "silent"))  # True
print(anagram_tekshirish("hello", "world"))  # False
```

```python
def anagram_tekshirish(s1, s2):
    return sorted(s1) == sorted(s2)

# Dastur ishlashi uchun misol:
print(anagram_tekshirish("listen", "silent"))  # True
print(anagram_tekshirish("hello", "world"))  # False
```

```python
def anagram_tekshirish(s1, s2):
    if sorted(s1) == sorted(s2):
        return True
    else:
        return False

# Dastur ishlashi uchun misol:
print(anagram_tekshirish("listen", "silent"))  # True
print(anagram_tekshirish("hello", "world"))  # False

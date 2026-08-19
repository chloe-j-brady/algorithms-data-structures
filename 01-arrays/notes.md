# Arrays
## Table of Contex
- Level 1 - Fundamentals
- level 2 - Easy Problems 
- Level 3 - Patterns 
- Level 4 - Interview Problems

## Level 1: What is an Array?

An array is a collection of values stored in a sequence.

In Python, arrays are commonly represented using lists.

```python
numbers = [10, 20, 30, 40, 50]
Index:     0    1    2    3    4
           ↓    ↓    ↓    ↓    ↓
Values:   10   20   30   40   50 
```
Python starts counting at 0 

``` python
numbers[0]  # 10
numbers[2]  # 30
numbers[4]  # 50
```

## Array operations

### Access
 
```python
numbers[2] = 30
``` 
- get the value at **Index** 2
- Access by index O(1)


### Update/change an element 

``` python 
numbers [2] = 100
[10, 20, 100, 40, 50]
```
### Length 

``` python 
len (numbers)
```

- returns 5 

### Loop through an array 

``` python 
for number in numbers:
    print(number)
```
- O(n) because you potentially visit every element
### Looping with indexes
-sometime you don't just want the values 
- you need to know where they are
```python
for i in range(len(arr)):
    print(i, arr[i])
arr = [10, 20, 30, 40]
0 10
1 20
2 30
3 40
```


## Functions

### Adding elements 
append() adds an element to the end.
```python
arr = [10, 20, 30]

arr.append(40)
[10, 20, 30, 40]
```
- append = o(1) amortized 

### Adding at specific point 
insert() you can insert at a specific position:
```python
arr.insert (1,99)
[10, 99, 20, 30]
```
- o(n) because elements may need to shift 

### Removing elements 
Remove last element 
- pop() - removes the last element O(1)
Remove by index
- pop(0) - O(n) because the remaining elements have to shift 

### Searching 
Linear seach = O(n)
```python 
for i in range(len(arr)):
    if arr[i] == target:
        return i
```

## Level 2: Easy Problems

### Linear Search 

Given an array and a target, find the index of the target.
``` python
numbers = [4, 8, 15, 16, 23, 42]
target = 23
4 → 8 → 15 → 16 → 23
                   ↑
                found!
``` 
at index 4 

**Step 1: Think Like the Computer**
- Start at the begining
- we will return the index

**Step 2: What tools do we need?**
- A FOR loop 
```python 
for i in range(len(numbers)):
    if numbers [i] == target:
        return i 
return -1

```











## Level 3 Patterns: 
### Two Pointers

Two pointers means using two indexes to work through an array.

For reversing an array:
- One pointer starts at the beginning.
- One pointer starts at the end.
- Swap the values.
- Move the left pointer forward.
- Move the right pointer backward.
- Stop when the pointers meet.

Example:

```text
[1, 2, 3, 4, 5]
 ↑           ↑
left        right

[5, 2, 3, 4, 1]
    ↑     ↑
   left  right

[5, 4, 3, 2, 1]
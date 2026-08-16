# Arrays

## What is an Array?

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
numbers[2]
``` 
- get the value at **Index** 2

### Change 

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

- Very important!! 
numbers = [4, 8, 15, 16, 23, 42]

# First element 
print (numbers[0]) # Output: 4

#Last element
print (numbers[5]) # Output: 42

#third element
print (numbers[2]) # Output: 15

#length of the array
print (len(numbers)) # Output: 6

#every element in the array
for i in numbers:
    print(i) # Output: 4, 8, 15, 16, 23, 42


#Reverse the array - two pointer approach
number = [1, 2, 3, 4, 5]
left = 0
right = 4

while left < right:
    number[left], number[right] = number[right], number[left]
    left += 1 #move forward
    right -= 1 #move backward

print(number) # Output: [5, 4, 3, 2, 1]


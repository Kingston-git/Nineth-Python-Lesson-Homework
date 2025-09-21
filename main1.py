numberLargest = int(input("Enter the largest number: "))
numberSmallest = int(input("Enter the smallest number: "))

a = numberLargest
b = numberSmallest

while numberSmallest:
    numberStore = numberSmallest
    numberSmallest = numberLargest % numberSmallest
    numberLargest = numberStore

lcm = numberLargest
lcm = (a * b) // lcm

print("LCM is", lcm)

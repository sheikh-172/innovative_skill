print("=" * 24)
print("Welcome to Pattern Game")
print("=" * 24)
# Step 3
num = int(input("Enter a number: "))

for i in range(1, num + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()

# Step 4
print("\nReverse Pattern:")

for i in range(num, 0, -1):
    for j in range(1, i + 1):
        print(j, end="")
    print()

# Step 5

import time

countdown = int(input("\nEnter countdown number: "))

while countdown >= 1:
    print(countdown)
    time.sleep(1)
    countdown -= 1

print("Game Started!")

# Step 6
print("\nStar Pattern:")

for i in range(1, num + 1):
    for j in range(i):
        print("*", end="")
    print()

print("\nReverse Star Pattern:")

for i in range(num, 0, -1):
    for j in range(i):
        print("*", end="")
    print()

# Step 7
print("\nLoop Challenge:")

count = 1

while count <= 5:
    print(count)
    count += 1
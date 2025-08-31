# Write a program to satisfy the following conditions of the given range:
# If the number is divisible by 20, it provides an output "twist."
# If the number is divisible by 15, it will pass (no output).
# If the number is divisible by 5, it will give an output “fizz.”
# If the number is divisible by 3, it will give an output "buzz."
# Otherwise, it will give the output of that number.
a = int(input("Enter a random number."))
if a%20 == 0:
    print("twist")
elif a%15 == 0:
    pass
elif a%5 == 0:
    print("fizz")
elif a%3 == 0:
    print("buzz")
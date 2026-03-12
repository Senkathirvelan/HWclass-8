current_num1 = int(input("Enter the first (interchanged) number: "))
current_num2 = int(input("Enter the second (interchanged) number: "))
current_num3 = int(input("Enter the third (interchanged) number: "))
print(f"\nBefore correction: {current_num1}, {current_num2}, {current_num3}")
original_num1, original_num2, original_num3 = current_num2, current_num3, current_num1
print("\nOriginal (corrected) numbers:")
print(f"Original first number: {original_num1}")
print(f"Original second number: {original_num2}")
print(f"Original third number: {original_num3}")
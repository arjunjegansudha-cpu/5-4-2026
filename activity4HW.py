user_input = input("Enter a number: ")

digits_only = user_input.replace("-", "").replace(".", "")

print(f"Total digits: {len(digits_only)}")
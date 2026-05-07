def find_max_value(numbers):
    if len(numbers) == 0:
        return None

    max_value = numbers[0]

    for num in numbers[1:]:
        if num > max_value:
            max_value = num

    return max_value


numbers = [10, 25, 5, 78, 34, 90, 2]

result = find_max_value(numbers)

if result is not None:
    print("Maximum value is:", result)
else:
    print("List is empty")

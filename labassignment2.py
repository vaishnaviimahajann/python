def count_frequency(elements):
    freq = {}

    for item in elements:
        if item in freq:
            freq[item] += 1
        else:
            freq[item] = 1

    return freq


elements = ["Vaishnavi", "sharvnee", "rucha", "khushi", "snehal"]

result = count_frequency(elements)

print("Frequency of elements:")
print(result)

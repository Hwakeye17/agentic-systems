def print_even_numbers(numbers):
    even_numbers = []
    for num in numbers:
        if num % 2 == 0:
            even_numbers.append(num)
    return even_numbers

# Example usage
if __name__ == "__main__":    
    input_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    result = print_even_numbers(input_list)
    print("Even numbers:", result)
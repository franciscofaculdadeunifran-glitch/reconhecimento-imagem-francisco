def calculate_list_statistics(numbers):
    """
    Calcula estatísticas básicas de uma lista de números.

    Args:
        numbers (list): Lista de números.

    Returns:
        tuple: (total, média, máximo, mínimo)
    """
    if not numbers:
        return 0, 0, 0, 0

    total = sum(numbers)
    average = total / len(numbers)
    maximum = max(numbers)
    minimum = min(numbers)
    return total, average, maximum, minimum

# Exemplo de uso
numbers = [23, 7, 45, 2, 67, 12, 89, 34, 56, 11]
total, average, maximum, minimum = calculate_list_statistics(numbers)
print("total:", total)
print("media:", average)
print("maior:", maximum)
print("menor:", minimum)
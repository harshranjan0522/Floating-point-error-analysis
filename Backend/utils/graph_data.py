def generate_error_data(value, iterations):
    results = []
    errors = []

    current = 0.0

    for i in range(1, iterations + 1):
        current += value
        expected = i * value
        error = current - expected

        results.append(current)
        errors.append(error * 1e16) 

    return {
        "iterations": list(range(1, iterations + 1)),
        "values": results,
        "errors": errors
    }
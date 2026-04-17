import struct
from decimal import Decimal, getcontext

getcontext().prec = 50  # high precision

# 🔹 Convert float to binary (IEEE 754)
def float_to_binary(num):
    [d] = struct.unpack(">Q", struct.pack(">d", num))
    return f"{d:064b}"

# 🔹 Perform operation
def analyze_operation(a, b, operation):
    if operation == "+":
        result = a + b
        expected = float(Decimal(str(a)) + Decimal(str(b)))
    elif operation == "-":
        result = a - b
        expected = float(Decimal(str(a)) - Decimal(str(b)))
    elif operation == "*":
        result = a * b
        expected = float(Decimal(str(a)) * Decimal(str(b)))
    elif operation == "/":
        result = a / b if b != 0 else None
        expected = float(Decimal(str(a)) / Decimal(str(b))) if b != 0 else None
    else:
        return {"error": "Invalid operation"}

    error = abs(result - expected)

    return {
        "result": result,
        "expected": expected,
        "error": error,
        "binary_result": float_to_binary(result)
    }
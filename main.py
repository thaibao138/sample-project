"""Máy tính dòng lệnh đơn giản: python3 main.py <số> <phép tính> <số>"""

import sys


def calculate(a, operator, b):
    """Trả về kết quả của phép tính giữa a và b."""
    if operator == "+":
        return a + b
    if operator == "-":
        return a - b
    if operator == "x":
        return a * b
    if operator == "/":
        if b == 0:
            raise ValueError("Không thể chia cho 0")
        return a / b
    raise ValueError(f"Phép tính không hợp lệ: {operator}")


def main():
    if len(sys.argv) != 4:
        print("Cách dùng: python3 main.py <số> <+ | - | x | /> <số>")
        return 1

    _, left, operator, right = sys.argv
    try:
        result = calculate(float(left), operator, float(right))
    except ValueError as error:
        print(f"Lỗi: {error}")
        return 1

    print(f"{left} {operator} {right} = {result:g}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

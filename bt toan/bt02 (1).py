import random
from fractions import Fraction

TOTAL_QUESTIONS = 10


def format_signed(value: int, suffix: str = "") -> str:
    sign = "+" if value >= 0 else "-"
    return f"{sign} {abs(value)}{suffix}"


def generate_basic():
    op = random.choice(["+", "-", "*", "/"])
    if op == "/":
        b = random.randint(1, 12)
        ans = random.randint(1, 12)
        a = b * ans
        return f"{a} / {b}", {Fraction(ans)}
    a, b = random.randint(1, 30), random.randint(1, 30)
    if op == "+":
        return f"{a} + {b}", {Fraction(a + b)}
    if op == "-":
        return f"{a} - {b}", {Fraction(a - b)}
    return f"{a} * {b}", {Fraction(a * b)}


def generate_multiplication_table():
    a, b = random.randint(2, 9), random.randint(1, 10)
    return f"{a} x {b}", {Fraction(a * b)}


def generate_linear():
    a = random.randint(1, 10)
    x = random.randint(-10, 10)
    b = -a * x
    a_str = "" if a == 1 else str(a)
    b_str = format_signed(b)
    return f"{a_str}x {b_str} = 0 (nhap x)", {Fraction(x)}


def generate_quadratic():
    a = random.choice([1, 2])
    x1 = random.randint(-6, 6)
    x2 = random.randint(-6, 6)
    b = -a * (x1 + x2)
    c = a * x1 * x2

    a_str = "" if a == 1 else str(a)
    b_str = format_signed(b, "x")
    c_str = format_signed(c)
    hint = (
        "nhap 1 nghiem neu nghiem kep, hoac 2 nghiem cach nhau boi dau phay (vd: -1, 3)"
    )
    return f"{a_str}x^2 {b_str} {c_str} = 0 ({hint})", {Fraction(x1), Fraction(x2)}


def generate_fraction():
    op = random.choice(["+", "-", "*", "/"])
    f1 = Fraction(random.randint(1, 9), random.randint(2, 9))
    f2 = Fraction(random.randint(1, 9), random.randint(2, 9))
    ops = {
        "+": f1 + f2,
        "-": f1 - f2,
        "*": f1 * f2,
        "/": f1 / f2,
    }
    return f"({f1}) {op} ({f2}) [nhap dang a/b]", {ops[op]}


def parse_fraction(text: str):
    try:
        return Fraction(text.strip())
    except (ValueError, ZeroDivisionError):
        return None


def parse_solutions(text: str):
    parts = [p.strip() for p in text.split(",") if p.strip()]
    if not parts:
        return None
    result = set()
    for p in parts:
        val = parse_fraction(p)
        if val is None:
            return None
        result.add(val)
    return result


def run_quiz(choice: str):
    generators = {
        "1": generate_basic,
        "2": generate_multiplication_table,
        "3": generate_linear,
        "4": generate_quadratic,
        "5": generate_fraction,
    }
    generator = generators[choice]

    history = []
    score = 0

    for i in range(1, TOTAL_QUESTIONS + 1):
        q, expected_set = generator()

        print(f"\nBai toan {i}/{TOTAL_QUESTIONS}:\n{q}")
        raw = input("Dap an cua ban la: ")
        user_ans = parse_solutions(raw)

        is_correct = user_ans is not None and user_ans == expected_set
        if is_correct:
            score += 1

        expected_display = ", ".join(str(v) for v in sorted(expected_set))
        history.append((i, q, expected_display, raw.strip(), is_correct))

    print("\nBan da lam bai xong, ket qua nhu sau:")
    for idx, q, expected_display, raw, ok in history:
        status = "Dung" if ok else "Sai"
        print(f"Bai {idx}: {q} => Dap an: {expected_display} | Ban nhap: {raw} => {status}")
    print(f"Diem so cuoi cung ban dat duoc la: {score}/{TOTAL_QUESTIONS} diem")


def main():
    while True:
        print("\n=== MENU ON TAP TOAN HOC ===")
        print("1. Tinh toan co ban")
        print("2. Ghi nho bang cuu chuong")
        print("3. Giai phuong trinh bac nhat")
        print("4. Giai phuong trinh bac hai")
        print("5. Tinh toan phan so")
        print("0. Thoat")

        choice = input("Chon chuc nang: ").strip()
        if choice == "0":
            break
        if choice in {"1", "2", "3", "4", "5"}:
            run_quiz(choice)
        else:
            print("Lua chon khong hop le.")


if __name__ == "__main__":
    main()

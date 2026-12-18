import random
from fractions import Fraction

TOTAL_QUESTIONS = 10


def generate_basic():
    op = random.choice(["+", "-", "*", "/"])
    if op == "/":
        b = random.randint(1, 12)
        ans = random.randint(1, 12)
        a = b * ans
        return f"{a} / {b}", Fraction(ans)
    a, b = random.randint(1, 30), random.randint(1, 30)
    if op == "+":
        return f"{a} + {b}", Fraction(a + b)
    if op == "-":
        return f"{a} - {b}", Fraction(a - b)
    return f"{a} * {b}", Fraction(a * b)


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
    return f"({f1}) {op} ({f2}) [nhap dang a/b]", ops[op]


def parse_fraction(text: str):
    try:
        return Fraction(text.strip())
    except (ValueError, ZeroDivisionError):
        return None


def run_quiz(choice: str):
    history = []
    score = 0

    for i in range(1, TOTAL_QUESTIONS + 1):
        if choice == "1":
            q, expected = generate_basic()
        elif choice == "2":
            a, b = random.randint(2, 9), random.randint(1, 10)
            q, expected = f"{a} x {b}", Fraction(a * b)
        elif choice == "5":
            q, expected = generate_fraction()
        else:
            # Tạm đặt placeholder cho pt bậc nhất (3) và bậc hai (4)
            a = random.randint(1, 10)
            x = random.randint(-10, 10)
            b = -a * x
            q, expected = f"{a}x + ({b}) = 0 (nhap x)", Fraction(x)

        print(f"\nBai toan can giai nhu sau:\n{q} = ???")
        raw = input("Dap an cua ban la: ")
        user_ans = parse_fraction(raw)

        is_correct = user_ans is not None and user_ans == expected
        if is_correct:
            score += 1

        history.append((i, q, expected, raw.strip(), is_correct))

    print("\nBan da lam bai xong, ket qua nhu sau:")
    for idx, q, expected, raw, ok in history:
        status = "Dung" if ok else "Sai"
        print(f"Bai {idx}: {q} = {expected}, Dap an cua ban: {raw} => {status}")
    print(f"Diem so cuoi cung ban dat duoc la: {score} diem")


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

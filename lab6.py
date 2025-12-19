import re
import sympy as sp

# -------------------------------------------------
# (Optional) LLM ашиглах бол: USE_LLM = True
# Transformers/Keras асуудлаас сэргийлж framework="pt" (PyTorch)
# -------------------------------------------------
USE_LLM = False
generator = None

if USE_LLM:
    from transformers import pipeline
    generator = pipeline(
        "text-generation",
        model="gpt2",
        framework="pt",
        device=-1
    )

# -------------------------------------------------
# 1) Utility: extract integers
# -------------------------------------------------
def extract_numbers(text: str):
    return [int(x) for x in re.findall(r"-?\d+", text)]

# -------------------------------------------------
# 2) Core solver: returns (kind, answer, steps)
# -------------------------------------------------
def solve_math(problem: str):
    p = problem.lower().strip()
    steps = []

    # A) Multiplication: "256 * 13"
    if "*" in p:
        nums = extract_numbers(p)
        if len(nums) >= 2:
            a, b = nums[0], nums[1]
            ans = a * b
            steps = [f"{a} * {b} = {ans}"]
            return ("Үржих", ans, steps)

    # B) Ratio / unit price: "3 алим 1500₮"
    if "алим" in p and ("бол" in p or "нэг" in p):
        nums = extract_numbers(p)
        if len(nums) >= 2:
            count, total = nums[0], nums[1]
            ans = total / count
            steps = [f"Нийт үнэ / тоо = {total} / {count} = {ans}"]
            return ("Харьцаа", ans, steps)

    # C) Linear equation with x: "x + 5 = 12, x хэд вэ?"
    if "x" in p and "=" in p:
        # зөвхөн тэгшитгэлийн хэсгийг салгана (таслал, асуултын тэмдэг г.м. хаяна)
        eq_part = p.split(",")[0]
        eq_part = re.sub(r"[^0-9xX\+\-\*\/\=\(\)\.\s]", " ", eq_part)  # зөвхөн math тэмдэгтүүд үлдээнэ
        eq_part = eq_part.replace(" ", "")

        if "=" in eq_part:
            left, right = eq_part.split("=")
            x = sp.symbols("x")
            equation = sp.Eq(sp.sympify(left), sp.sympify(right))
            sol = sp.solve(equation, x)

            if sol:
                ans = sol[0]
                steps = [
                    f"Тэгшитгэл: {left} = {right}",
                    f"x = {ans}"
                ]
                return ("Тэгшитгэл", ans, steps)

    # D) Pythagorean theorem: "3 ба 4 ... гипотенуз"
    if "пифагор" in p or "гипотенуз" in p:
        nums = extract_numbers(p)
        if len(nums) >= 2:
            a, b = nums[0], nums[1]
            ans = (a**2 + b**2) ** 0.5
            steps = [
                f"c = sqrt(a^2 + b^2)",
                f"c = sqrt({a}^2 + {b}^2) = sqrt({a*a} + {b*b}) = sqrt({a*a + b*b}) = {ans}"
            ]
            return ("Геометр (Пифагор)", ans, steps)

    # E) Sequence: "5, 10, 20, ... дарааллын 7 дахь гишүүн"
    if "дараал" in p:
        nums = extract_numbers(p)

        # Нэгдүгээр 3 гишүүн + n хэрэгтэй (жишээ: 5,10,20,... 7 дахь)
        # nums жишээ: [5,10,20,7]
        if len(nums) >= 4:
            a1, a2, a3, n = nums[0], nums[1], nums[2], nums[-1]

            # Геометр шалгах (a2/a1 == a3/a2)
            if a1 != 0 and a2 != 0 and (a2 / a1) == (a3 / a2):
                r = a2 / a1
                ans = a1 * (r ** (n - 1))
                steps = [
                    f"Геометр дараалал (r = {a2}/{a1} = {r})",
                    f"a_n = a1 * r^(n-1) = {a1} * {r}^({n-1}) = {ans}"
                ]
                return ("Геометр дараалал", ans, steps)

            # Арифметик (a2-a1 == a3-a2)
            d = a2 - a1
            if (a3 - a2) == d:
                ans = a1 + (n - 1) * d
                steps = [
                    f"Арифметик дараалал (d = {a2} - {a1} = {d})",
                    f"a_n = a1 + (n-1)d = {a1} + ({n-1})*{d} = {ans}"
                ]
                return ("Арифметик дараалал", ans, steps)

            # Хэрвээ тодорхойгүй бол ойролцоогоор тайлбар
            return ("Дараалал (тодорхойгүй төрөл)", "Тодорхойлох боломжгүй", ["Дарааллын төрлийг (арифметик/геометр) тогтоож чадсангүй."])

    return ("Тодорхойгүй", "Бодлогыг таньж чадсангүй", ["Дэмжигдээгүй хэлбэрийн бодлого байна."])

# -------------------------------------------------
# 3) Explanation (template + optional LLM polishing)
# -------------------------------------------------
def explain(problem: str, kind: str, answer, steps):
    base = []
    base.append(f"Бодлогын төрөл: {kind}")
    base.append(f"Бодлого: {problem}")
    base.append("Алхамчилсан бодолт:")
    for i, s in enumerate(steps, 1):
        base.append(f"{i}. {s}")
    base.append(f"Эцсийн хариу: {answer}")
    text = "\n".join(base)

    if USE_LLM and generator is not None:
        prompt = f"""Дараах тайлбарыг Монгол хэлээр илүү ойлгомжтой, товч болгоод зас:
{text}
"""
        try:
            out = generator(prompt, max_new_tokens=120)[0]["generated_text"]
            return out
        except Exception:
            return text

    return text

# -------------------------------------------------
# 4) Chat loop
# -------------------------------------------------
print("🧮 LLM + Python тоо боддог чатбот (exit гэж бичвэл гарна)")
print("Тайлбар: LLM-ийг хүсвэл USE_LLM=True болгож асаана.\n")

while True:
    q = input("Бодлого оруулна уу: ").strip()
    if q.lower() == "exit":
        print("👋 Чатбот хаагдлаа")
        break

    kind, ans, steps = solve_math(q)
    print("\n" + explain(q, kind, ans, steps))
    print("-" * 60)

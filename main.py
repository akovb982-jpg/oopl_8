import math


def gen_a(x):
    """Генератор: x_k = x^k / k"""
    k = 1
    xk = x
    while True:
        yield xk
        k += 1
        xk = xk * x * (k - 1) / k


def task_a(x, n):
    print(f"\na) x={x}, n={n}: x_k = x^k / k")
    gen = gen_a(x)
    for k in range(1, n + 1):
        val = next(gen)
        print(f"   x_{k} = {val:.6f}")


def gen_b():
    """Генератор часткових добутків P_n"""
    factorial = 1
    product = 1
    i = 1
    while True:
        factorial *= (i + 1)
        product /= factorial
        yield product
        i += 1


def task_b(n):
    print(f"\nb) n={n}: P_n = П(1/(i+1)!), i=1..n")
    gen = gen_b()
    for i in range(1, n + 1):
        val = next(gen)
    print(f"   P_{n} = {val:.10f}")


def gen_c():
    """Генератор визначників: D_1=2, D_2=1, D_n=2*D_{n-1}-3*D_{n-2}"""
    d_prev2 = 2
    d_prev1 = 1
    yield d_prev2
    yield d_prev1
    while True:
        d = 2 * d_prev1 - 3 * d_prev2
        yield d
        d_prev2, d_prev1 = d_prev1, d


def task_c(n):
    print(f"\nc) n={n}: визначник тридіагональної матриці")
    gen = gen_c()
    for i in range(1, n + 1):
        val = next(gen)
    print(f"   D_{n} = {val}")


def gen_d():
    """Генератор часткових сум S_n"""
    a_prev2 = 0
    a_prev1 = 1
    power2 = 2
    s = power2 * a_prev2
    yield s
    power2 *= 2
    s += power2 * a_prev1
    yield s
    k = 3
    while True:
        power2 *= 2
        a = a_prev1 + k * a_prev2
        s += power2 * a
        yield s
        a_prev2, a_prev1 = a_prev1, a
        k += 1


def task_d(n):
    print(f"\nd) n={n}: S_n = Σ 2^k * a_k, a_1=0, a_2=1, a_k=a_{{k-1}}+k*a_{{k-2}}")
    gen = gen_d()
    for i in range(1, n + 1):
        val = next(gen)
    print(f"   S_{n} = {val}")


def gen_e(x):
    """Генератор членів ряду sin(x) = Σ (-1)^k * x^(2k+1) / (2k+1)!"""
    k = 0
    term = x
    while True:
        yield term
        k += 1
        term = -term * x * x / ((2 * k) * (2 * k + 1))


def task_e(x, eps):
    print(f"\ne) sin({x}) через ряд Тейлора, eps={eps}")
    gen = gen_e(x)
    s = 0
    k = 0
    while True:
        term = next(gen)
        s += term
        k += 1
        if abs(term) < eps:
            break
    print(f"   Наш результат:  sin({x}) ≈ {s:.10f}  (членів: {k})")
    print(f"   math.sin({x})  = {math.sin(x):.10f}")
    print(f"   Похибка:        {abs(s - math.sin(x)):.2e}")


if __name__ == "__main__":
    task_a(x=2.0, n=7)
    task_b(n=5)
    task_c(n=6)
    task_d(n=6)
    task_e(x=1.0, eps=1e-9)

    task_e(x=math.pi / 4, eps=1e-10)
    task_e(x=math.pi / 6, eps=1e-10)

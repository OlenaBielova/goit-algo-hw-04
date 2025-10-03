# Сніжинка Коха (рекурсія)
# Запуск: python3 task_2.py "рівень рекурсії"

import math
import argparse
import matplotlib.pyplot as plt

cos60 = 0.5
sin60 = math.sqrt(3) / 2

def koch_points(p1, p2, n):
    #Повертає список точок для відрізка Коха між p1 і p2 на рівні n
    x1, y1 = p1
    x2, y2 = p2
    if n == 0:
        return [p1, p2]

    ax = x1 + (x2 - x1) / 3
    ay = y1 + (y2 - y1) / 3
    bx = x1 + 2 * (x2 - x1) / 3
    by = y1 + 2 * (y2 - y1) / 3

    vx = bx - ax
    vy = by - ay

    # поворот (v) на +60° навколо A
    px = ax + cos60 * vx - sin60 * vy
    py = ay + sin60 * vx + cos60 * vy

    A = (ax, ay)
    B = (bx, by)
    P = (px, py)

    # 4 підвідрізки
    s1 = koch_points(p1, A, n - 1)
    s2 = koch_points(A, P, n - 1)
    s3 = koch_points(P, B, n - 1)
    s4 = koch_points(B, p2, n - 1)

    # Склеюємо, уникаючи дублювання кінцевих точок підпослідовностей
    return s1[:-1] + s2[:-1] + s3[:-1] + s4

def snowflake(n):
    #Генерує точки повної сніжинки (3 сторони трикутника)
    
    # Рівносторонній трикутник зі стороною 1
    p1 = (0.0, 0.0)
    p2 = (1.0, 0.0)
    # третя вершина — поворот вектора p2-p1 на +60° від p1
    vx, vy = (p2[0] - p1[0], p2[1] - p1[1])
    p3 = (p1[0] + cos60 * vx - sin60 * vy, p1[1] + sin60 * vx + cos60 * vy)

    s1 = koch_points(p1, p2, n)
    s2 = koch_points(p2, p3, n)
    s3 = koch_points(p3, p1, n)

    # об’єднуємо три сторони, уникаючи дубльованих вершин
    pts = s1[:-1] + s2[:-1] + s3
    return pts

def main():
    parser = argparse.ArgumentParser(description="Сніжинка Коха (рекурсія).")
    parser.add_argument("n", type=int, help="рівень рекурсії (0,1,2,...)")
    args = parser.parse_args()

    if args.n < 0:
        raise SystemExit("Рівень рекурсії має бути >= 0")

    pts = snowflake(args.n)
    xs = [x for x, _ in pts] + [pts[0][0]]
    ys = [y for _, y in pts] + [pts[0][1]]

    plt.figure()
    plt.plot(xs, ys)
    plt.axis("equal")
    plt.axis("off")
    plt.title(f"Koch snowflake (n={args.n})")
    plt.show()

if __name__ == "__main__":
    main()


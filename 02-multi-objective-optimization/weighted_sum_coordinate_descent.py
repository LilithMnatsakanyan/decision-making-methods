"""
Բազմաչափանիշային օպտիմալացում
  • Կշռային գործակիցների եղանակ:   F(X) = α1·f1(X) + α2·f2(X) + ... → min
  • Կոորդինատային վայրէջքի մեթոդ:  F-ի մինիմումի որոնում D տիրույթում

Ինչպես օգտագործել նոր խնդրի համար.
  Փոխել միայն «ՄՈՒՏՔԱՅԻՆ ՏՎՅԱԼՆԵՐ» բաժինը.
    - criteria     → նպատակային ֆունկցիաները (բոլորը → min)
    - constraints  → սահմանափակումները g(X) <= 0 տեսքով
    - weights      → կշիռները (գումարը պետք է լինի 1)
    - x0, h, eps   → սկզբնական կետը, սկզբնական քայլը, ճշտությունը

  Եթե որևէ ֆունկցիա → max է, գրել այն մինուսով (max f = −min(−f))։
  Աշխատում է ցանկացած քանակի փոփոխականների և չափանիշների համար։
"""

# ՄՈՒՏՔԱՅԻՆ ՏՎՅԱԼՆԵՐ ----------------

# Նպատակային ֆունկցիաներ. x[0] = x1, x[1] = x2, ...
criteria = [
    lambda x: (x[0] - 2) ** 2 + (x[1] - 4) ** 2,      # f1 → min
    lambda x: x[0] ** 2 + (x[1] + 3) ** 2,            # f2 → min
]

# Սահմանափակումներ g(X) <= 0 տեսքով
#   (x1+5)^2 + (x2-1)^2 <= 9   →   (x1+5)^2 + (x2-1)^2 - 9 <= 0
#   x1 <= -4                   →   x1 + 4 <= 0
constraints = [
    lambda x: (x[0] + 5) ** 2 + (x[1] - 1) ** 2 - 9,  # g1
    lambda x: x[0] + 4,                               # g2
]

weights = [0.5, 0.5]   # α1, α2  (0 <= α <= 1, Σα = 1)
x0 = [-5, 1]           # սկզբնական կետ
h = 1.0                # սկզբնական քայլ
eps = 0.001            # ճշտություն (կանգ, երբ h < eps)

# Գծագիր (միայն 2 փոփոխականի դեպքում)
draw_plot = True                  # False → առանց գծագրի
plot_range = None                 # օր. [(-9, 4), (-7, 7)]; None → ավտոմատ
plot_file = "solution.png"


# ՕԺԱՆԴԱԿ ՖՈՒՆԿՑԻԱՆԵՐ --------------

def is_feasible(x):
    """X-ը թույլատրելի է (X ∈ D), եթե բոլոր g_i(X) <= 0։"""
    return all(g(x) <= 1e-12 for g in constraints)


def penalty(x):
    """Տուգանային ֆունկցիա. Q(X) = Σ g_i(X)^2 միայն խախտված (g_i > 0) պայմանների համար։"""
    return sum(g(x) ** 2 for g in constraints if g(x) > 0)


def neighbors(x, step):
    """X ± h·e_i կետերը՝ հերթով ըստ ամեն կոորդինատի։"""
    result = []
    for i in range(len(x)):
        for sign in (+1, -1):
            y = list(x)
            y[i] += sign * step
            result.append((y, i, sign))
    return result


def fmt(x):
    return "(" + "; ".join(f"{v:g}" for v in x) + ")"


# ՔԱՅԼ 0. Թույլատրելի սկզբնական կետ (եթե x0-ն D-ից դուրս է)

def find_feasible_point(x, step):
    """Կոորդինատային որոնմամբ փոքրացնում ենք Q-ն մինչև 0։"""
    print("X0-ն D-ից դուրս է, փնտրում ենք թույլատրելի կետ (Q -> 0).")
    while penalty(x) > 0 and step >= eps:
        best = min((y for y, _, _ in neighbors(x, step)), key=penalty)
        if penalty(best) < penalty(x):
            x = best
            print(f"   X = {fmt(x)},  Q = {penalty(x):g}")
        else:
            step /= 2
    if penalty(x) > 0:
        raise ValueError("Թույլատրելի կետ չգտնվեց")
    return x


# ԿՈՈՐԴԻՆԱՏԱՅԻՆ ՎԱՅՐԷՋՔԻ ՄԵԹՈԴ ---------------

def coordinate_descent(F, x, step, verbose=True):
    """
    Կանոն.
      1) հերթով փորձում ենք X + h·e1, X − h·e1, X + h·e2, ...
      2) կետն ընդունում ենք, եթե X ∈ D  և  F-ը փոքրանում է
      3) եթե ոչ մի ուղղությամբ բարելավում չկա → h = h/2
      4) կանգ, երբ h < eps
    """
    k = 0
    path = [list(x)]
    if verbose:
        print(f"{'k':>3} | {'X':>22} | {'F(X)':>10} | {'h':>8} | մեկնաբանություն")
        print("-" * 72)
        print(f"{k:>3} | {fmt(x):>22} | {F(x):>10.4f} | {step:>8g} | սկզբնական կետ")

    while step >= eps:
        moved = False
        for y, i, sign in neighbors(x, step):
            if is_feasible(y) and F(y) < F(x):
                x = y
                k += 1
                moved = True
                path.append(list(x))
                if verbose:
                    s = "+" if sign > 0 else "−"
                    print(f"{k:>3} | {fmt(x):>22} | {F(x):>10.4f} | {step:>8g} | X {s} h·e{i + 1}")
                break
        if not moved:
            step /= 2
            if verbose:
                print(f"{'':>3} | {'':>22} | {'':>10} | {step:>8g} | բարելավում չկա → h = h/2")
    return x, path


# ԳԾԱԳԻՐ (2 փոփոխականի դեպքում) ----------------

def draw(F, path, x_opt, start_point):
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    # Գծագրի սահմանները. ավտոմատ՝ կետերի շուրջը
    if plot_range:
        (xa, xb), (ya, yb) = plot_range
    else:
        pts = np.array(path + [start_point])
        cx, cy = pts.mean(axis=0)
        r = max(np.ptp(pts[:, 0]), np.ptp(pts[:, 1]), 4) * 1.5 + 2
        xa, xb, ya, yb = cx - r, cx + r, cy - r, cy + r

    X1, X2 = np.meshgrid(np.linspace(xa, xb, 500), np.linspace(ya, yb, 500))
    P = [X1, X2]
    fig, ax = plt.subplots(figsize=(8, 8))

    # D տիրույթ՝ այնտեղ, որտեղ բոլոր g_i <= 0
    mask = np.ones_like(X1, dtype=bool)
    for g in constraints:
        mask &= g(P) <= 0
    ax.contourf(X1, X2, mask.astype(float), levels=[0.5, 1.5], colors=["#4C9F70"], alpha=0.35)

    # Սահմանափակումների եզրերը g_i = 0
    for i, g in enumerate(constraints, 1):
        cs = ax.contour(X1, X2, g(P), levels=[0], colors="#2E6B4A", linewidths=1.5)
        ax.clabel(cs, fmt={0: f"g{i}=0"}, fontsize=9)

    # Առանձին չափանիշների և F-ի մակարդակի գծերը
    colors = ["#C0504D", "#4F81BD", "#E8A33D", "#8064A2"]
    for i, f in enumerate(criteria):
        ax.contour(X1, X2, f(P), levels=8, colors=colors[i % 4], linewidths=0.6, alpha=0.45)
    FP = F(P)
    cs = ax.contour(X1, X2, FP, levels=[F(x_opt)] + list(np.linspace(F(x_opt), FP.max(), 7)[1:]),
                    colors="#7F3F98", linewidths=1.2)
    ax.clabel(cs, fmt="F=%.1f", fontsize=8)

    # Իտերացիաների ճանապարհը
    pth = np.array(path)
    ax.plot(pth[:, 0], pth[:, 1], "-o", color="black", ms=5, lw=1.5, label="Իտերացիաներ")
    for k, (a, b) in enumerate(path):
        ax.annotate(f"X{k}", (a, b), textcoords="offset points", xytext=(-14, 6), fontsize=8)
    if list(start_point) != list(path[0]):
        ax.plot(*start_point, "ks", ms=6)
        ax.annotate("X0 (սկզբնական)", start_point, textcoords="offset points", xytext=(6, 6), fontsize=8)

    ax.plot(*x_opt, "*", color="#7F3F98", ms=18,
            label=f"X* = ({x_opt[0]:.3g}; {x_opt[1]:.3g}),  F = {F(x_opt):.4g}")

    ax.axhline(0, color="gray", lw=0.6); ax.axvline(0, color="gray", lw=0.6)
    ax.set_xlim(xa, xb); ax.set_ylim(ya, yb); ax.set_aspect("equal")
    ax.set_xlabel("x1"); ax.set_ylabel("x2"); ax.grid(alpha=0.3)
    ax.set_title("Կշռային եղանակ + կոորդինատային վայրէջք\n"
                 "կանաչ՝ D տիրույթ, մանուշակագույն՝ F-ի մակարդակի գծեր")
    ax.legend(loc="lower left", fontsize=9)
    fig.savefig(plot_file, dpi=150, bbox_inches="tight")
    print(f"\nԳծագիրը պահպանվեց՝ {plot_file}")



# ԼՈՒԾՈՒՄ ---------------------

if __name__ == "__main__":
    assert abs(sum(weights) - 1) < 1e-9, "Կշիռների գումարը պետք է լինի 1"

    # Կշռային գործակիցների եղանակ
    def F(x):
        return sum(a * f(x) for a, f in zip(weights, criteria))

    print("=" * 72)
    print("ԿՇՌԱՅԻՆ ԳՈՐԾԱԿԻՑՆԵՐԻ ԵՂԱՆԱԿ + ԿՈՈՐԴԻՆԱՏԱՅԻՆ ՎԱՅՐԷՋՔ")
    print("=" * 72)
    print(f"Կշիռներ α = {weights}")

    x = list(map(float, x0))
    if is_feasible(x):
        print(f"X0 = {fmt(x)} ∈ D:  " +
              ", ".join(f"g{i + 1} = {g(x):g}" for i, g in enumerate(constraints)))
    else:
        x = find_feasible_point(x, h)
        print(f"Թույլատրելի սկզբնական կետ՝ X0 = {fmt(x)}")
    print()

    x_opt, path = coordinate_descent(F, x, h)

    print("\nՊԱՏԱՍԽԱՆ")
    print(f"   X* = {fmt([round(v, 4) for v in x_opt])}")
    for i, f in enumerate(criteria, 1):
        print(f"   f{i}(X*) = {f(x_opt):.4f}")
    print(f"   F(X*)  = {F(x_opt):.4f}")
    print("\nՍտուգում (բոլորը պետք է <= 0 լինեն).")
    for i, g in enumerate(constraints, 1):
        print(f"   g{i}(X*) = {g(x_opt):.4f}")

    if draw_plot and len(x0) == 2:
        draw(F, path, x_opt, list(map(float, x0)))

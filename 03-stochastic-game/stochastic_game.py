"""
Բազմաքայլ ստոխաստիկ խաղ
  • Յուրաքանչյուր մատրիցային խաղ բերվում է գծային ծրագրավորման խնդրի
  • ԳԾԽ-ն լուծվում է սիմպլեքս մեթոդով
  • Իտերացիաներ. V0 = 0 → լուծում → տեղադրում → ... մինչև |V_it − V_it-1| <= ε

Ինչպես օգտագործել նոր խնդրի համար.
  Փոխել միայն «ՄՈՒՏՔԱՅԻՆ ՏՎՅԱԼՆԵՐ» բաժինը։
  Մատրիցի ամեն տարր գրվում է որպես (c, {l: q}).
     c         → ընթացիկ շահումը
     {l: q}    → «q·G_l» գումարելիները (l-ը խաղի համարն է)
  Օրինակներ.
     -2             →  (-2, {})
     1 + 0.5·G2     →  (1, {2: 0.5})
     5 + 0.3·G2 + 0.1·G4  →  (5, {2: 0.3, 4: 0.1})
  Մատրիցները կարող են լինել ցանկացած m×n չափի, խաղերը՝ ցանկացած քանակի։
"""

# ՄՈՒՏՔԱՅԻՆ ՏՎՅԱԼՆԵՐ ---------------------

games = {
    1: [[(-2, {}),          (4, {})],
        [(1, {2: 0.5}),     (-2, {4: 0.7})]],

    2: [[(-3, {1: 0.5}),    (4, {3: 0.6})],
        [(1, {}),           (-1, {4: 0.1})]],

    3: [[(5, {2: 0.3}),     (-2, {})],
        [(-1, {1: 0.5}),    (2, {4: 0.4})]],

    4: [[(-3, {}),          (-4, {3: 0.1})],
        [(-4, {2: 0.2}),    (-1, {1: 0.9})]],
}

eps = 0.01          # ճշտություն
max_iter = 100      # իտերացիաների առավելագույն քանակ
show_details = 1    # քանի իտերացիայի սիմպլեքս աղյուսակները տպել (0 = ոչ մեկը)
k_fixed = 4         # բոլոր մատրիցներին ավելացվող թիվը, ինչպես տետրում (+4)։
                    # None → ավտոմատ ընտրում է ամեն խաղի համար (միշտ անվտանգ)։
                    # Եթե ֆիքսված k-ով H-ում հայտնվի <= 0 տարր, կոդը ավտոմատ կմեծացնի k-ն։


# 1. Մատրիցի կառուցում ընթացիկ արժեքներով -----------------------

def build_matrix(game, V):
    """a_ij = c_ij + Σ q_ij^l · V_l"""
    return [[c + sum(q * V[l] for l, q in links.items()) for c, links in row]
            for row in game]


# 2. Թամբակետի ստուգում (մաքուր ստրատեգիաներ) -------------------------

def saddle_point(G):
    """α = max_i min_j g_ij,  β = min_j max_i g_ij"""
    alpha = max(min(row) for row in G)
    beta = min(max(G[i][j] for i in range(len(G))) for j in range(len(G[0])))
    return alpha, beta


# 3. Սիմպլեքս մեթոդ.  Σ y_j → max,  H·y <= 1,  y >= 0   ---------------------------

def print_table(T, basis, names):
    print("        " + "".join(f"{nm:>9}" for nm in names) + f"{'b':>9}")
    for r, row in enumerate(T[:-1]):
        print(f"   {names[basis[r]]:>4} " + "".join(f"{v:9.4f}" for v in row))
    print("     −Δ " + "".join(f"{v:9.4f}" for v in T[-1]))


def simplex(H, verbose=False):
    m, n = len(H), len(H[0])
    names = [f"y{j + 1}" for j in range(n + m)]   # y1..yn՝ հիմնական, մնացածը՝ լրացուցիչ

    # Սկզբնական աղյուսակ. [H | I | 1],  վերջին տողը՝ −Δ = (−1, ..., −1, 0, ..., 0 | 0)
    T = [list(map(float, H[i])) + [1.0 if k == i else 0.0 for k in range(m)] + [1.0]
         for i in range(m)]
    T.append([-1.0] * n + [0.0] * m + [0.0])
    basis = list(range(n, n + m))                 # սկզբնական բազիս՝ լրացուցիչ փոփոխականներ

    if verbose:
        print_table(T, basis, names)

    while True:
        # մտնող փոփոխական՝ −Δ տողի ամենաբացասական տարրը
        col = min(range(n + m), key=lambda j: T[-1][j])
        if T[-1][col] >= -1e-12:
            break                                 # բացասական չկա → օպտիմալ է

        # դուրս եկող փոփոխական՝ ամենափոքր b/a (a > 0)
        ratios = [T[i][-1] / T[i][col] if T[i][col] > 1e-12 else float("inf")
                  for i in range(m)]
        row = min(range(m), key=lambda i: ratios[i])
        if ratios[row] == float("inf"):
            raise ValueError("ԳԾԽ-ն սահմանափակ չէ")

        if verbose:
            print(f"   → մտնում է {names[col]}, դուրս է գալիս {names[basis[row]]}, "
                  f"առանցքային տարր = {T[row][col]:.4f}")

        # վերահաշվարկ. առանցքային տողը բաժանում ենք, մյուսներից հանում ենք
        pivot = T[row][col]
        T[row] = [v / pivot for v in T[row]]
        for i in range(m + 1):
            if i != row:
                factor = T[i][col]
                T[i] = [a - factor * b for a, b in zip(T[i], T[row])]
        basis[row] = col

        if verbose:
            print_table(T, basis, names)

    y = [0.0] * (n + m)
    for r, bv in enumerate(basis):
        y[bv] = T[r][-1]
    Z = T[-1][-1]
    x = T[-1][n:n + m]                            # երկակի լուծումը (A խաղացողի համար)
    return y[:n], x, Z


# 4. Մատրիցային խաղի լուծում ---------------------------------

def solve_game(G, verbose=False):
    """
      H = G + k  (որ բոլոր տարրերը լինեն > 0, ուրեմն v > 0)
      v_H = 1/Z*,  v = v_H − k
      q_j = y_j·v_H  (B),   p_i = x_i·v_H  (A)
    """
    k_auto = max(0, -min(min(row) for row in G)) + 1
    k = k_auto if k_fixed is None else max(k_fixed, k_auto)
    H = [[g + k for g in row] for row in G]

    if verbose:
        alpha, beta = saddle_point(G)
        print(f"   α = {alpha:.4f}, β = {beta:.4f} → "
              + ("թամբակետ կա (մաքուր ստրատեգիաներ)" if abs(alpha - beta) < 1e-9
                 else "α ≠ β → խառը ստրատեգիաներ, լուծում ենք ԳԾԽ"))
        print(f"   k = {k:g},  H = G + k = {[[round(v, 4) for v in r] for r in H]}")
        print("   ԳԾԽ.  y1 + ... + yn → max,  H·y <= 1,  y >= 0")

    y, x, Z = simplex(H, verbose)
    vH = 1 / Z
    v = vH - k
    q = [yj * vH for yj in y]
    p = [xi * vH for xi in x]
    if verbose:
        print(f"   Z* = {Z:.4f},  v_H = 1/Z* = {vH:.4f},  v = v_H − k = {v:.4f}")
        print(f"   p = {[round(t, 4) for t in p]},  q = {[round(t, 4) for t in q]}")
    return v, p, q


# 5. Իտերացիոն ալգորիթմ ------------------------------

if __name__ == "__main__":
    ids = sorted(games)
    V = {l: 0.0 for l in ids}                    # V0 = (0, 0, ..., 0)

    print("=" * 72)
    print("ԲԱԶՄԱՔԱՅԼ ՍՏՈԽԱՍՏԻԿ ԽԱՂ")
    print("=" * 72)

    history = []
    for it in range(1, max_iter + 1):
        verbose = it <= show_details
        if verbose:
            print(f"\n----- Իտերացիա {it},  V = {[round(V[l], 4) for l in ids]} -----")

        results = {}
        for l in ids:
            G = build_matrix(games[l], V)
            if verbose:
                print(f"\nG{l} = {[[round(v, 4) for v in r] for r in G]}")
            results[l] = solve_game(G, verbose)

        V_new = {l: results[l][0] for l in ids}
        diff = max(abs(V_new[l] - V[l]) for l in ids)
        history.append((it, V_new, diff))
        V = V_new
        if diff <= eps and it > 1:
            break

    print("\nԻՏԵՐԱՑԻԱՆԵՐԻ ԱՂՅՈՒՍԱԿ")
    print(f"{'it':>3} " + "".join(f"{'v' + str(l):>10}" for l in ids) + f"{'max|ΔV|':>11}")
    for it, Vi, d in history:
        print(f"{it:>3} " + "".join(f"{Vi[l]:10.4f}" for l in ids)
              + (f"{d:11.4f}" if it > 1 else f"{'—':>11}"))

    print(f"\nՊԱՏԱՍԽԱՆ (ε = {eps})")
    for l in ids:
        v, p, q = results[l]
        print(f"   G{l}:  v = {v:8.4f},  p* = {[round(t, 3) for t in p]},  "
              f"q* = {[round(t, 3) for t in q]}")

"""Վճիռ կայացնելու չափանիշների մակարդակի գծերը (u, v) հարթության վրա։

Ամեն վճիռ մեկ կետ է. u-ն արդյունքն է F1 արտաքին պայմանի դեպքում, v-ն՝ F2-ի դեպքում։
Կետերի շուրջ գծված ուղղանկյունը վճիռների ընտրման դաշտն է։
"""
import io
import os

import numpy as np
import matplotlib.pyplot as plt
from PIL import Image


def best_decisions(points, K, minimize=False):
    """Վերադարձնում է չափանիշի օպտիմալ արժեքը և այն ստացող բոլոր կետերը։"""
    values = [K(u, v) for u, v in points]
    best = min(values) if minimize else max(values)
    return best, [p for p, val in zip(points, values) if np.isclose(val, best)]


def draw_field(ax, points, title):
    """Կետերը և վճիռների ընտրման դաշտը։"""
    x = [p[0] for p in points]
    y = [p[1] for p in points]
    ax.scatter(x, y, color="blue", zorder=3, label="Վճիռներ")
    ax.add_patch(plt.Rectangle((min(x), min(y)), max(x) - min(x), max(y) - min(y),
                               fill=False, edgecolor="green", linewidth=2))
    ax.set_xlim(0, max(x) + 2)
    ax.set_ylim(0, max(y) + 2)
    ax.set_xlabel("u (F1)")
    ax.set_ylabel("v (F2)")
    ax.set_title(title)


def draw_level(ax, K, k, **style):
    """K(u, v) = k մակարդակի գիծը։"""
    u, v = np.meshgrid(np.linspace(*ax.get_xlim(), 400), np.linspace(*ax.get_ylim(), 400))
    ax.contour(u, v, K(u, v), levels=[k], colors="red", **style)


def draw_criterion(points, K, formula, minimize=False, gif=None):
    """Ցույց է տալիս մակարդակի գծերը և օպտիմալ վճիռը, իսկ gif-ի դեպքում պահում է անիմացիան։

    K-ն գնահատման ֆունկցիան է, formula-ն՝ դրա գրառումը վերնագրի համար։
    """
    best, winners = best_decisions(points, K, minimize)
    values = [K(u, v) for u, v in points]
    if minimize:                       # մեծ k-ից դեպի փոքրը
        levels = [k for k in range(int(np.ceil(max(values))), -1, -1) if k > best]
    else:                              # փոքր k-ից դեպի մեծը
        levels = [k for k in range(0, int(np.ceil(best)) + 1) if k < best]

    def finish(ax):
        draw_level(ax, K, best, linewidths=2.5)
        ax.scatter(*zip(*winners), marker="*", s=260, color="gold", edgecolor="black",
                   zorder=4, label="Օպտիմալ վճիռ")
        ax.legend(loc="upper right")

    if gif:
        os.makedirs(os.path.dirname(gif) or ".", exist_ok=True)
        frames = []
        for k in levels + [best]:
            f, a = plt.subplots(figsize=(5, 4.4))
            draw_field(a, points, f"{formula} = {k:g}")
            if k == best:
                finish(a)
            else:
                draw_level(a, K, k, linewidths=2)
            buffer = io.BytesIO()
            f.savefig(buffer, format="png", dpi=80)
            plt.close(f)
            frames.append(Image.open(buffer).convert("P", palette=Image.ADAPTIVE, colors=64))
        frames[0].save(gif, save_all=True, append_images=frames[1:], loop=0,
                       duration=[600] * (len(frames) - 1) + [2500])

    fig, ax = plt.subplots(figsize=(6, 5))
    draw_field(ax, points, f"{formula},  օպտիմումը՝ {best:g}")
    for k in levels:
        draw_level(ax, K, k, linewidths=0.8, alpha=0.4)
    finish(ax)
    plt.show()
    print("Օպտիմալ արժեքը:", round(float(best), 4))
    print("Օպտիմալ վճիռը (u, v):", *[tuple(p) for p in winners])

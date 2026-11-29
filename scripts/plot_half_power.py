"""Compare reciprocal and reciprocal-square-root unit-valued pairings."""

import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    output = Path(__file__).resolve().parents[1] / "assets" / "half-power-pairing.png"
    output.parent.mkdir(parents=True, exist_ok=True)
    teal, orange, navy = "#137C83", "#EAA34A", "#17384F"
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 11,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.labelcolor": navy, "text.color": navy, "axes.edgecolor": "#BAC8CF",
    })
    fig, (left, right) = plt.subplots(1, 2, figsize=(13.5, 5.7))
    fig.patch.set_facecolor("#FBFCFD")
    fig.suptitle("Unit-valued pairing for the half-power sum", fontsize=22, fontweight="bold", y=0.97)
    fig.text(0.5, 0.875, "The paired total remains 1; the boundary and starting values change", ha="center", fontsize=12)
    ks = list(range(8))
    values = [1 / math.sqrt(k + 2) for k in ks]
    complements = [1 - value for value in values]
    left.bar(ks, values, color=teal, width=0.65, label=r"$1/\sqrt{k+2}$")
    left.bar(ks, complements, bottom=values, color=orange, width=0.65,
             label=r"$1-1/\sqrt{k+2}$")
    left.axhline(1, color=navy, linewidth=1.2, linestyle="--")
    left.text(0, values[0] / 2, "0.7071", color="white", ha="center", va="center", fontsize=9)
    left.text(0, values[0] + complements[0] / 2, "0.2929", ha="center", va="center", fontsize=9)
    left.plot(ks, values, color=navy, marker="o", markersize=4, linewidth=1.1)
    left.set(title="Half-power terms and their complements", xlabel="Term index k",
             ylabel="Pair value", xticks=ks, yticks=[0, 0.5, 1], ylim=(0, 1.16))
    left.legend(loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=2, frameon=False)

    xs = [1 + i * 9 / 500 for i in range(501)]
    right.plot(xs, [1 / math.sqrt(x) for x in xs], color=teal, linewidth=2.5,
               label=r"Half-power boundary: $1/\sqrt{x}$")
    right.plot(xs, [1 / x for x in xs], color=navy, linewidth=2.1, linestyle="--",
               label=r"Original boundary: $1/x$")
    sample_xs = [k + 2 for k in ks]
    right.scatter(sample_xs, values, color=teal, s=28, zorder=4)
    right.scatter([2], [0.5], color=navy, s=28, zorder=4)
    right.annotate(r"$x=2$: $1/\sqrt{2}\approx0.7071$", xy=(2, values[0]),
                   xytext=(3.3, 0.88), fontsize=10,
                   arrowprops={"arrowstyle": "->", "color": teal})
    right.annotate(r"$x=2$: $1/2$", xy=(2, 0.5), xytext=(3.3, 0.58), fontsize=10,
                   arrowprops={"arrowstyle": "->", "color": navy})
    right.set(title="Different curves, the same pairing rule", xlabel="Denominator x (bar index k = x - 2)",
              ylabel="Lower-segment height", xlim=(1, 10), ylim=(0, 1.08))
    right.grid(axis="y", alpha=0.18)
    right.legend(loc="upper center", bbox_to_anchor=(0.5, -0.18), frameon=False, fontsize=10)
    fig.subplots_adjust(left=0.07, right=0.98, bottom=0.25, top=0.76, wspace=0.28)
    fig.text(0.07, 0.025, r"At $n=0$: $A_0=1/\sqrt{2}$ and $B_0=1-1/\sqrt{2}$; one pair sums exactly to 1.", fontsize=11)
    fig.savefig(output, dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(output)


if __name__ == "__main__":
    main()

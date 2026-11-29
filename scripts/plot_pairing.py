"""Render the README figure from exact finite rational sums."""

from fractions import Fraction
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator


def main():
    root = Path(__file__).resolve().parents[1]
    output = root / "assets" / "synchronized-pairing.png"
    output.parent.mkdir(parents=True, exist_ok=True)
    teal, orange, navy = "#137C83", "#EAA34A", "#17384F"
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 11,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.labelcolor": navy, "text.color": navy, "axes.edgecolor": "#BAC8CF",
    })
    fig, (left, right) = plt.subplots(1, 2, figsize=(13.5, 5.7))
    fig.patch.set_facecolor("#FBFCFD")
    fig.suptitle("Synchronized harmonic pairs", fontsize=23, fontweight="bold", y=0.97)
    fig.text(0.5, 0.875, "The same index range, one complementary partner per term", ha="center", fontsize=12)

    indices = list(range(8))
    harmonic = [float(Fraction(1, k + 2)) for k in indices]
    complement = [float(Fraction(k + 1, k + 2)) for k in indices]
    left.bar(indices, harmonic, color=teal, width=0.65, label=r"$1/(k+2)$")
    left.bar(indices, complement, bottom=harmonic, color=orange, width=0.65,
             label=r"$(k+1)/(k+2)$")
    left.axhline(1, color=navy, linewidth=1.2, linestyle=(0, (4, 3)))
    left.text(0, 0.25, r"$\frac{1}{2}$", ha="center", va="center", color="white", fontsize=19)
    left.text(0, 0.75, r"$\frac{1}{2}$", ha="center", va="center", color=navy, fontsize=19)
    left.set(title="Each pair sums to 1", xlabel="Term index k", ylabel="Pair value",
             ylim=(0, 1.16), xticks=indices, yticks=[0, 0.5, 1])
    left.legend(loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=2, frameon=False)

    ns = list(range(21))
    hs = [sum((Fraction(1, k + 2) for k in range(n + 1)), Fraction()) for n in ns]
    ts = [sum((Fraction(k + 1, k + 2) for k in range(n + 1)), Fraction()) for n in ns]
    right.plot(ns, [float(h + t) for h, t in zip(hs, ts)], color=navy,
               linewidth=2.2, linestyle="--", label=r"$\widetilde H_n+\widetilde T_n=n+1$")
    right.plot(ns, [float(t) for t in ts], color=orange, linewidth=2.6, label=r"$\widetilde T_n$")
    right.plot(ns, [float(h) for h in hs], color=teal, linewidth=2.6, label=r"$\widetilde H_n$")
    right.scatter([0], [0.5], s=50, color=teal, zorder=5, edgecolor="white")
    right.annotate(r"$n=0$: both sums equal $\frac{1}{2}$", xy=(0, 0.5), xytext=(3, 5.5),
                   fontsize=10, arrowprops={"arrowstyle": "->", "color": navy},
                   bbox={"boxstyle": "round,pad=0.4", "fc": "white", "ec": "#D8E1E6"})
    right.set(title="Cumulative sums: n + 1 terms each", xlabel="Auxiliary index n",
              ylabel="Partial-sum value", xlim=(-0.6, 20.5), ylim=(-0.6, 22))
    right.xaxis.set_major_locator(MaxNLocator(integer=True, nbins=5))
    right.grid(axis="y", alpha=0.18)
    right.legend(loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=1,
                 frameon=False, fontsize=10)
    fig.subplots_adjust(left=0.07, right=0.98, bottom=0.25, top=0.76, wspace=0.28)
    fig.text(0.07, 0.025, r"$H_0=0$ is the empty ordinary sum; $\widetilde H_0=1/2$ contains one auxiliary term.",
             fontsize=11)
    fig.savefig(output, dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(output)


if __name__ == "__main__":
    main()

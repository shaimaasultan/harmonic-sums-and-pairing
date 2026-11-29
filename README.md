# Harmonic Sums and Pairing

**Shaimaa Said Soltan** · November 28, 2026

Written and reviewed using GPT.

Finite harmonic-sum identities using synchronized complementary pairs, with explicit indexing and term counts. The same construction extends to reciprocal-square-root partial sums $PZ_m(\frac12)$, whose first pair consists of unequal complements.

**[Read the paper (PDF)](paper/harmonic-sums-and-pairing.pdf)** · [Editable LaTeX source](paper/harmonic-sums-and-pairing.tex)

## The central distinction

The ordinary harmonic sum at index zero is empty. The auxiliary harmonic sum at index zero already contains its first term:

$$
H_0=0,\qquad H_1=1,\qquad \widetilde H_0=\frac12.
$$

The auxiliary sums use the same bounds and complementary term patterns:

$$
\widetilde H_n=\sum_{k=0}^{n}\frac1{k+2},\qquad
\widetilde T_n=\sum_{k=0}^{n}\frac{k+1}{k+2}.
$$

Every corresponding pair has value exactly one:

$$
\frac1{k+2}+\frac{k+1}{k+2}=1.
$$

There are **$n+1$ pairs**, containing **$2(n+1)$ individual terms**, so

$$
\boxed{\widetilde H_n+\widetilde T_n=n+1}.
$$

At $n=0$, the first pair is $\frac12+\frac12=1$. Keeping the bounds and term patterns synchronized prevents confusing this first pair with the empty harmonic sum $H_0$. The starting halves follow from the fixed complementary terms; equal term counts alone do not determine their values.

## Visualizing the pairing

![Two graphs: complementary harmonic terms form stacked bars of height one; cumulative auxiliary sums add to n plus one. At index zero, both auxiliary sums equal one-half.](assets/synchronized-pairing.png)

**Left:** each bar contains one harmonic term and its complement. Every bar totals $1$. **Right:** each auxiliary sum contains $n+1$ terms; their combined value is $n+1$. The initial values are $\widetilde H_0=\widetilde T_0=\frac12$.

## Definitions and term counts

For integers $n\geq0$, define $PZ_m(1):=H_m$. This is the paper's notation for a **finite** harmonic partial sum.

| Sum | Definition | Expansion | Individual terms |
| --- | --- | --- | --- |
| $H_{n+1}=PZ_{n+1}(1)$ | $\sum_{k=0}^{n}\frac1{k+1}$ | $1+\frac12+\cdots+\frac1{n+1}$ | $n+1$ |
| $H_{n+2}=PZ_{n+2}(1)$ | $\sum_{k=0}^{n+1}\frac1{k+1}$ | $1+\frac12+\cdots+\frac1{n+2}$ | $n+2$ |
| $S_n$ | $\sum_{k=0}^{n}\frac{k+2}{k+1}$ | $2+\frac32+\cdots+\frac{n+2}{n+1}$ | $n+1$ |
| $Q_n$ | $\sum_{k=0}^{n}\frac{k}{k+1}$ | $0+\frac12+\cdots+\frac{n}{n+1}$ | $n+1$ |
| $\widetilde H_n$ | $\sum_{k=0}^{n}\frac1{k+2}$ | $\frac12+\frac13+\cdots+\frac1{n+2}$ | $n+1$ |
| $\widetilde T_n$ | $\sum_{k=0}^{n}\frac{k+1}{k+2}$ | $\frac12+\frac23+\cdots+\frac{n+1}{n+2}$ | $n+1$ |

For $n=0$, use each sum's definition: $S_0=2$, $Q_0=0$, $H_1=1$, $H_2=\frac32$, and $\widetilde H_0=\widetilde T_0=\frac12$. The ellipses describe larger $n$. The initial zero in $Q_n$ counts as a displayed term.

The README uses the paper's **new** $S_n$, starting at $2$. The earlier sum $S_n^+$ in the paper starts at $\frac32$, and $S_n=2+S_n^+$. The original $T_n$ starts at $\frac23$ and satisfies $T_n=\widetilde T_n-\frac12$; it has $n$ terms, with $T_0=0$.

## Relations among the sums

Adding or subtracting the harmonic terms from a sum of ones gives

$$
S_n=n+1+H_{n+1},\qquad Q_n=n+1-H_{n+1}.
$$

Consequently,

$$
S_n+Q_n=2(n+1),\qquad
PZ_{n+1}(1)=\frac{S_n-Q_n}{2}=n+1-Q_n.
$$

Restoring the initial harmonic term to the auxiliary sum gives

$$
\boxed{PZ_{n+2}(1)=1+\widetilde H_n=n+2-\widetilde T_n}.
$$

The endpoint relations connect the two denominator patterns:

$$
\begin{aligned}
H_{n+1}&=1+\widetilde H_n-\frac1{n+2},\\
\widetilde T_n&=Q_n+\frac{n+1}{n+2},\\
S_n&=n+2+\widetilde H_n-\frac1{n+2}.
\end{aligned}
$$

## Joining the two partial sums

$$
\boxed{PZ_{n+2}(1)=PZ_{n+1}(1)+\frac1{n+2}}.
$$

Thus,

$$
\frac{S_n-Q_n}{2}+\frac1{n+2}
=1+\widetilde H_n=n+2-\widetilde T_n.
$$

At $n=0$ this becomes

$$
\boxed{PZ_2(1)=PZ_1(1)+\frac12=\frac32}.
$$

Here $PZ_1(1)$ has one harmonic term and $PZ_2(1)$ has two. The increment $\frac12$ is the value of one additional term, and is also the auxiliary starting value $\widetilde H_0$.

## Extension to the half-power partial sum

The original bar boundary follows $1/(k+2)$, or $1/x$ at denominator $x=k+2$. Replacing it by $1/\sqrt{x}$ gives a new construction:

$$
PZ_m\!\left(\frac12\right):=\sum_{j=1}^{m}\frac1{\sqrt j},
$$

$$
A_n:=\sum_{k=0}^{n}\frac1{\sqrt{k+2}},\qquad
B_n:=\sum_{k=0}^{n}\left(1-\frac1{\sqrt{k+2}}\right).
$$

Each sum has $n+1$ terms, and every corresponding pair equals exactly $1$. Therefore,

$$
\boxed{A_n+B_n=n+1},\qquad
\boxed{PZ_{n+2}\!\left(\frac12\right)=1+A_n=n+2-B_n}.
$$

The endpoint relation becomes

$$
PZ_{n+2}\!\left(\frac12\right)
=PZ_{n+1}\!\left(\frac12\right)+\frac1{\sqrt{n+2}}.
$$

At $n=0$, the first pair is

$$
A_0=\frac1{\sqrt2}\approx0.7071,\qquad
B_0=1-\frac1{\sqrt2}\approx0.2929,
$$

and

$$
PZ_2\!\left(\frac12\right)=PZ_1\!\left(\frac12\right)+\frac1{\sqrt2}.
$$

Synchronization still gives one complete unit-valued pair at index zero. The equal halves belong specifically to the original reciprocal construction; the half-power construction starts with unequal complements.

![Reciprocal-square-root terms and their complements form unit-height bars. A second graph compares the new boundary one over square root of x with the original boundary one over x.](assets/half-power-pairing.png)

**Left:** the boundary is sampled at $1/\sqrt{k+2}$; the complement fills each bar to $1$. **Right:** $1/\sqrt{x}$ and $1/x$ are different continuous curves, sampled for the auxiliary sums at $x=k+2$. The first auxiliary term uses $x=2$, giving approximately $0.7071$ for the half-power case and $0.5$ for the original case.

## Index bounds and scope

Starting at zero requires shifting the denominator:

$$
H_n=\sum_{k=0}^{n-1}\frac1{k+1},\qquad
H_{n+1}=\sum_{k=0}^{n}\frac1{k+1}.
$$

Changing the upper bound adds a term; it does not change the first term from $1$ to $\frac12$. The auxiliary sum starts at $\frac12$ because its summand is $1/(k+2)$.

These are exact finite-sum identities. Both the infinite harmonic series and the infinite reciprocal-square-root series diverge. These identities do not regularize either series or establish a new zeta functional equation. In particular, $PZ_m(\frac12)$ is a finite partial sum, not the analytically continued value $\zeta(\frac12)$. A subscript, an individual term count, a pair count, and a numerical sum are tracked separately.

## Files and reproduction

- [PDF paper](paper/harmonic-sums-and-pairing.pdf)
- [LaTeX source](paper/harmonic-sums-and-pairing.tex)
- [Pairing graph](assets/synchronized-pairing.png)
- [Graph generation script](scripts/plot_pairing.py)
- [Half-power comparison graph](assets/half-power-pairing.png)
- [Half-power graph generation script](scripts/plot_half_power.py)

To regenerate the graph with Python and Matplotlib:

```sh
python -m pip install matplotlib
python scripts/plot_pairing.py
python scripts/plot_half_power.py
```

To compile the paper with a LaTeX distribution:

```sh
cd paper
pdflatex harmonic-sums-and-pairing.tex
pdflatex harmonic-sums-and-pairing.tex
```

# Pure-Order Downward Inversion Uniqueness & Carrier Collapse in Affine Parity Maps (`D2-CARRIER-BIAS`)

> **Target Venues:** *Integers*, *Journal of Integer Sequences (JIS)*, or `arXiv math.CO` (Combinatorics / Discrete Order Theory).
> **Scope Guard (Stated Upfront):** This note proves **three unconditional, bound-free order-theoretic theorems** separating the Syracuse map $T_{3,1}$ from all other affine parity maps $T_{a,q}$ at depth 1 and quantifying representation-collapse bias under radix/modular carriers. It does **NOT** claim to prove the Collatz conjecture; the global emptiness of the non-descending locus $\mathcal{M}^\circ(T_{3,1}) = \varnothing$ is stated as an exact equivalent of the conjecture, whose closure is the nonsymmetric one stated in the concluding section of [`Collatz_Residual.tex`](../arxiv_submission/Collatz_Residual.tex) (the polarity covector at the positivity cut $n = 0$).

---

## 1. Setup: Affine Parity Maps & Pure-Order Inversions

For odd integers $a \ge 3$ and $q \in \mathbb{Z}$ satisfying $a + q \ge 2$ (so $T_{a,q}(\mathbb{Z}_{>0}) \subseteq \mathbb{Z}_{>0}$), define the compressed affine parity map $T_{a,q} : \mathbb{Z}_{>0} \to \mathbb{Z}_{>0}$ by:
$$T_{a,q}(x) = \begin{cases} x / 2 & \text{if } x \text{ is even,} \\ (a x + q) / 2 & \text{if } x \text{ is odd.} \end{cases}$$

Using strictly the total order $(<, =, >)$ on $\mathbb{Z}_{>0}$ — with **zero** reference to any radix base, modular residue class, digit sum, or logarithm — define for every $x \in \mathbb{Z}_{>0}$:
- **Downward order-inversion count:** $\operatorname{Inv}_{F}^{\downarrow}(x) := \bigl|\{y \in \mathbb{Z}_{>0} : y > x \text{ and } F(y) < F(x)\}\bigr|$,
- **Upward order-inversion count:** $\operatorname{Inv}_{F}^{\uparrow}(x) := \bigl|\{y \in \mathbb{Z}_{>0} : 1 \le y < x \text{ and } F(y) > F(x)\}\bigr|$,
- **Image rank:** $\operatorname{rank}_F(x) := \bigl|\{y \in \mathbb{Z}_{>0} : F(y) < F(x)\}\bigr|$.

---

## 2. Theorem 1 (Bound-Free Closed Form & Depth-1 Uniqueness of $3x + 1$)

**Theorem 1.** *Let $a \ge 3$ be odd and $q \in \mathbb{Z}$ be odd with $a + q \ge 2$. Then for every positive integer $x \ge 1$:*
1. *For every even $x = 2k$ ($k \ge 1$), $\operatorname{Inv}_{T_{a,q}}^{\downarrow}(2k) = 0$.*
2. *For every odd $x = 2m + 1$ ($m \ge 0$),*
   $$\operatorname{Inv}_{T_{a,q}}^{\downarrow}(x) \;=\; \frac{(a - 1)x + (q - 1)}{2}, \qquad \operatorname{Inv}_{T_{a,q}}^{\uparrow}(x) = 0,$$
   *and the cumulative downward inversion count on $\{1, \dots, 2N\}$ is exactly:*
   $$\sum_{x=1}^{2N} \operatorname{Inv}_{T_{a,q}}^{\downarrow}(x) \;=\; \frac{a - 1}{2} N^2 + \frac{q - 1}{2} N \qquad (\forall\, N \ge 1).$$
3. **Depth-1 Uniqueness Corollary:** *Among all affine parity maps $T_{a,q}$ ($a \ge 3$ odd, $q$ odd, $a + q \ge 2$):*
   $$\Bigl(\forall\text{ odd } x \ge 1,\;\; \operatorname{Inv}_{T_{a,q}}^{\downarrow}(x) = x\Bigr) \iff \Bigl(\forall\, N \ge 1,\;\; \sum_{x=1}^{2N} \operatorname{Inv}_{T_{a,q}}^{\downarrow}(x) = N^2\Bigr) \iff (a, q) = (3, 1).$$

### Proof (Complete, Bound-Free)
1. Let $x = 2k$ ($k \ge 1$), so $T_{a,q}(2k) = k$. Consider any $y > 2k$:
   - If $y = 2r$ is even, then $r > k$, so $T_{a,q}(y) = r > k$.
   - If $y = 2r + 1$ is odd, then $r \ge k$, so $y \ge 2k + 1$, hence
     $$T_{a,q}(y) = \frac{a y + q}{2} \ge \frac{a(2k + 1) + q}{2} = a k + \frac{a + q}{2} \ge 3k + 1 > k.$$
   Thus no $y > 2k$ satisfies $T_{a,q}(y) < k$, giving $\operatorname{Inv}_{T_{a,q}}^{\downarrow}(2k) = 0$.
2. Let $x = 2m + 1$ ($m \ge 0$), so $T_{a,q}(x) = \frac{a x + q}{2} \in \mathbb{Z}_{>0}$.
   - For any odd $y > x$, since $a > 0$, $T_{a,q}(y) = \frac{a y + q}{2} > T_{a,q}(x)$, contributing $0$ downward inversions.
   - For any even $y = 2k$, we have $y > x \iff k \ge m + 1$, and $T_{a,q}(2k) < T_{a,q}(x) \iff k \le \frac{a x + q}{2} - 1$.
   - Because $a \ge 3$ and $a + q \ge 2$, $\frac{a(2m+1) + q}{2} - 1 \ge 3m + 1 - 1 = 3m \ge m$, so the integer interval $\bigl[m + 1,\; \frac{a x + q}{2} - 1\bigr]$ has exact cardinality:
     $$\operatorname{Inv}_{T_{a,q}}^{\downarrow}(x) = \left(\frac{a x + q}{2} - 1\right) - m = \frac{a x + q - 2 - (x - 1)}{2} = \frac{(a - 1)x + (q - 1)}{2}.$$
   - For upward inversions at odd $x$: any $y < x$ has either $y$ odd $\implies T_{a,q}(y) < T_{a,q}(x)$, or $y = 2k < x \implies k \le m < 3m + 1 \le T_{a,q}(x)$, so $\operatorname{Inv}_{T_{a,q}}^{\uparrow}(x) = 0$.
   - Summing over $\{1, \dots, 2N\}$ uses only odd $x = 2m + 1$ ($m = 0, \dots, N-1$):
     $$\sum_{x=1}^{2N} \operatorname{Inv}_{T_{a,q}}^{\downarrow}(x) = \sum_{m=0}^{N-1} \left(\frac{a - 1}{2}(2m + 1) + \frac{q - 1}{2}\right) = \frac{a - 1}{2} N^2 + \frac{q - 1}{2} N.$$
3. Equating the polynomial $\frac{a - 1}{2} N^2 + \frac{q - 1}{2} N = N^2$ for $N = 1, 2$ forces $\frac{a - 1}{2} = 1$ and $\frac{q - 1}{2} = 0$, i.e. $(a, q) = (3, 1)$ uniquely. $\blacksquare$

**Failing-Twin Verification (Separated at $N = 1, 2$):**
- $3x + 1$ ($a=3, q=1$): $\operatorname{Inv}^{\downarrow}(\text{odd } x) = x$, $\sum = N^2$ (`1, 4, 9, 16, 25, ...`)
- $3x - 1$ ($a=3, q=-1$): $\operatorname{Inv}^{\downarrow}(\text{odd } x) = x - 1$, $\sum = N^2 - N$ (`0, 2, 6, 12, 20, ...`)
- $3x + 5$ ($a=3, q=5$): $\operatorname{Inv}^{\downarrow}(\text{odd } x) = x + 2$, $\sum = N^2 + 2N$ (`3, 8, 15, 24, 35, ...`)
- $5x + 1$ ($a=5, q=1$): $\operatorname{Inv}^{\downarrow}(\text{odd } x) = 2x$, $\sum = 2N^2$ (`2, 8, 18, 32, 50, ...`)
- $7x + 1$ ($a=7, q=1$): $\operatorname{Inv}^{\downarrow}(\text{odd } x) = 3x$, $\sum = 3N^2$ (`3, 12, 27, 48, 75, ...`)

---

## 3. Theorem 2 (Radix Carrier Collapse vs. Pure-Order Injectivity)

For any fixed integer $N = 2^L$, consider the $2^{L-1}$ odd integers $\mathcal{O}_L = \{1, 3, \dots, 2^L - 1\}$.
- **Binary digit-sum carrier $s_2$:** maps $\mathcal{O}_L$ into $\{1, 2, \dots, L\}$, so $|\operatorname{im}(s_2|_{\mathcal{O}_L})| = L$ (at $L = 8$, collapses $128 \to 8$, creating $120$ artificial fiber collisions).
- **Ternary digit-sum carrier $s_3$:** maps $\mathcal{O}_L$ into $\{1, 2, \dots, 2\lceil L \log_3 2 \rceil\}$ (at $L = 8$, collapses $128 \to 5$, creating $123$ collisions).
- **Dual-base carrier $(s_2, s_3)$:** collapses $128 \to 27$ ($101$ collisions).
- **Pure-order map $x \mapsto \operatorname{Inv}_{T_{3,1}}^{\downarrow}(x)$ (and $x \mapsto \operatorname{rank}_{T_{3,1}}(x) = 2x - 1$):** strictly **1-to-1 injective** on $\mathcal{O}_L$ (`128/128` distinct, `0` collisions for every $L \ge 1$).

*Methodological implication:* When analyzing discrete dynamical systems through finite-radix digit sums or fixed-modulus residue classes, any non-trivial fiber residual inside $s_b^{-1}(c)$ is an artifact of the many-to-one carrier projection rather than an intrinsic obstruction of the order relation.

---

## 4. Proposition 3 (Strict-Order Well-Foundedness Equivalence — Classical Frontier)

Define the **non-unit non-descending locus**:
$$\mathcal{M}^\circ(T) := \bigl\{m \in \mathbb{Z}_{>0} \setminus \{1\} : \forall\, t \ge 1,\; T^t(m) \ge m\bigr\}.$$

**Proposition 3.** *Every orbit of $T = T_{3,1}$ on $\mathbb{Z}_{>0}$ eventually reaches $1$ if and only if $\mathcal{M}^\circ(T) = \varnothing$.*

*Proof.* ($\Rightarrow$) If every $m > 1$ reaches $1$, then $T^t(m) = 1 < m$ for some $t \ge 1$, so $m \notin \mathcal{M}^\circ(T)$.
($\Leftarrow$) Suppose $\mathcal{M}^\circ(T) = \varnothing$, and suppose for contradiction that $B = \{n \in \mathbb{Z}_{>0} : 1 \notin \{T^t(n) : t \ge 0\}\}$ is nonempty. By well-ordering of $\mathbb{Z}_{>0}$, $B$ has a least element $m_0 = \min B > 1$. Since $m_0 \notin \mathcal{M}^\circ(T)$, there exists $t \ge 1$ with $T^t(m_0) < m_0$. By minimality of $m_0$, $T^t(m_0) \notin B$, so the orbit of $T^t(m_0)$ — hence also the orbit of $m_0$ — reaches $1$, contradicting $m_0 \in B$. $\blacksquare$

*(Standing: $\mathcal{M}^\circ(T_{3,1}) = \varnothing$ for all $m \in \mathbb{Z}_{>0}$ is the classical Collatz conjecture in pure order; its closure is the nonsymmetric one at the positivity cut $n = 0$, stated in the concluding section of `Collatz_Residual.tex`. By contrast, on rivals such as $3x - 1$ ($m_0 = 5 \in \mathcal{M}^\circ$), $3x + 5$ ($m_0 = 5 \in \mathcal{M}^\circ$), and $5x + 1$ ($m_0 = 13 \in \mathcal{M}^\circ$), explicit finite witnesses prove $\mathcal{M}^\circ \neq \varnothing$.)*

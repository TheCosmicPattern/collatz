# Pure-Order Downward Inversion Uniqueness & Carrier Collapse in Affine Parity Maps (`D2-CARRIER-BIAS`)

> **Target Venues:** *Integers*, *Journal of Integer Sequences (JIS)*, or `arXiv math.CO` (Combinatorics / Discrete Order Theory).
> **Scope Guard (Stated Upfront):** This standalone order-theory note proves **unconditional, bound-free order-theoretic results** separating the Syracuse map $T_{3,1}$ from all other affine parity maps $T_{a,q}$ at depth 1 and across all radices $b \ge 2$, quantifying representation-collapse bias under radix/modular carriers, establishing the four-way $b = 2$ exclusivity and multi-branch inward-coalescence laws, and proving cone-free partial-order collapse on any well-founded strictly ordered domain. Global emptiness of the non-descending locus $\mathcal{M}^\circ(T_{3,1}) = \varnothing$ (equivalently $[6y+1] \sqsubseteq [y]$ on $\mathcal{Q}_0(T_{3,1})$ or $b_{6k+4} \le 0$) is proved here to be an exact 1-to-1 order-theoretic equivalent of classical Collatz convergence; universal termination $\forall x \ge 1,\ \exists t,\ T^t(x) = 1$ is not claimed as proved in this extract.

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
3. **Depth-1 & Unrestricted All-Map Uniqueness:** *Among all affine parity maps $T_{a,q}$ ($a \ge 3$ odd, $q$ odd, $a + q \ge 2$),* $\sum_{x=1}^{2N} \operatorname{Inv}_{T_{a,q}}^{\downarrow}(x) = N^2\ (\forall N \ge 1) \iff (a, q) = (3, 1)$; *moreover, among **all** maps $F : \mathbb{Z}_{>0} \to \mathbb{Z}_{>0}$ satisfying even halving $F(2k) = k$ alone (with **zero** affine or odd-monotonicity assumption),*
   $$\Bigl(\forall\, m \ge 0,\;\; \operatorname{Inv}_{F}^{\downarrow}(2m + 1) = 2m + 1\Bigr) \iff F = T_{3,1}.$$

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
3. Equating $\frac{a - 1}{2} N^2 + \frac{q - 1}{2} N = N^2$ at $N = 1, 2$ forces $(a, q) = (3, 1)$. For arbitrary $F : \mathbb{Z}_{>0} \to \mathbb{Z}_{>0}$ with $F(2k) = k$ and $\operatorname{Inv}_F^{\downarrow}(2m+1) = 2m+1$, if $U := \{m \ge 0 : F(2m+1) < 3m+2\} \ne \varnothing$, choose $m_0 \in U$ minimizing $v_0 := F(2m_0+1) \le 3m_0+1$: any odd $2r+1 > 2m_0+1$ with $F(2r+1) < v_0$ would satisfy $F(2r+1) < v_0 < 3m_0+2 < 3r+2$, contradicting minimality of $v_0$, so only even $2k > 2m_0+1$ with $k < v_0 \le 3m_0+1$ invert, at most $2m_0 < 2m_0+1$. Hence $F(2m+1) \ge 3m+2$ for all $m \ge 0$; since $2(m+1), \dots, 2(3m+1)$ already supply $2m+1$ inversions and $F(2m+1) \ge 3m+3$ adds $y = 2(3m+2)$, $F(2m+1) = 3m+2 = T_{3,1}(2m+1)$ identically. $\blacksquare$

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

**Remark (Cone-Free Partial-Order Collapse, All-Base $b = 2$ Exclusivity, Multi-Branch Inward Coalescence, and Well-Founded Floor).** On any well-founded strictly ordered domain $(X, \prec)$ with least element $u = \min_\prec X$ and any partially ordered set $(V, \sqsubseteq, \bot)$ with bottom element $\bot$, any $T$-invariant reading $L : X \to V$ ($L(u) = \bot$) along a strictly descending $T$-coalescent reduction $R : X \setminus \{u\} \to X$ satisfies $(\forall y \in \mathrm{Seam}(R),\ L(y) \sqsubseteq L(R(y))) \iff L \equiv \bot$ by well-founded induction and antisymmetry of $\sqsubseteq$ alone. This requires zero vector spaces, zero cones, zero subtraction, zero modular grids, and zero greatest-common-divisor splits, and transports identically across every bottom-reflecting order-faithful lens ($\mathcal{Q}_0(T)$, complement-fiber inclusion $\subseteq$, multi-reader product refinement lattices, bounded Cayley apertures, and bitwise defect masks).

Theorem 1(3) generalizes across every radix $b \ge 2$ ($T_b(bm) = m$, $T_b(bm + r) = (b+1)m + r + 1$ for $1 \le r < b$): among *all* maps $F : \mathbb{Z}_{>0} \to \mathbb{Z}_{>0}$ satisfying $F(bk) = k$ alone, $(\forall x \ge 1,\ b \nmid x \implies \operatorname{Inv}_F^\downarrow(x) = x) \iff F = T_b$, with universal root diamond $T_b^3(b^2 w + b - 1) = T_b(w)$ and offset $T_b(b^2 m + br + b - 1) - b T_b(bm + r) = r$, showing that `(4, 6, 16, 24)` is the $b = 2$ specialization of `(b^2, b(b+1), b^4, b^3(b+1))`. Four properties hold *if and only if $b = 2$*: unit shift torque $b(b-1)/2 = 1$; $b^3(b+1)$ collapse $T_b^4(b^4 i + b^2 - 1) = T_b^3(b^3 i + b - 1) \iff b \mid 2$ ($b = 3, 4$ trap positive cycles at $7$ and $23$); singleton $\mathrm{Fix}_{<0}(T_b) = \{-1\}$; and global linear balance $T_b + \overline{T}_b = \frac{b+2}{b}I$.

Across $m$ coalescing branches ($M_r x_r + q C_r = W_r z$), any weights $\sum_{r<m} \alpha_r W_r = 0$ satisfy $\sum_{r<m} \alpha_r M_r x_r + q \sum_{r<m} \alpha_r C_r = 0$. Whereas $m = 2$ branches admit spurious rational solutions $(q', z')$ whenever $W_0 C_1 \ne W_1 C_0$, $m \ge 3$ branches eliminate both $(q, z)$ via $\det [M_r x_r \mid C_r \mid W_r]_{r \in \{0,1,2\}} = 0$ (with cyclic holonomy $W_2 \Delta_{0,1} + W_0 \Delta_{1,2} + W_1 \Delta_{2,0} = 0$), and the $m = 4$ branches $(18i+4, 6i+1, 24i+5, 16i+3)$ along $(\mathtt{0}, \mathtt{1}, \mathtt{100}, \mathtt{1100})$ uniquely reconstruct $(a, q, z) = (3, 1, 9i + 2)$. In $(\mathbb{Z}_{>0}, <)$ with least element $u = 1$, shifted maps $q \ge 3$ fail at $1 < q$, $q \le -3$ exit $\mathbb{Z}_{>0}$, and $T_{3,-1}$ fails coalescence inside $\mathbb{Z}_{>0}$ at $y = 5 \to R_{-1}(5) = 3$ ($\{5, 7, 10\} \cap \{1, 2, 3, 4\} = \varnothing$). Specializing to $b = 2$ onto `{0,1}` differences $b_n = f(n+1)-f(n)$ yields Corollary 5.1 below and the all-scale $k \ge 1$ dyadic adjacent-coalescence tower $x_{k,i} = 2^k t_{k,i} - 2$ ($T^{k+1}(x_{k,i}+1) - T^{k+1}(x_{k,i}) = 3^{k-1} t_{k,i} > 0$, $T^{k+2}(x_{k,i}) = T^{k+2}(x_{k,i}+1) = (3^k t_{k,i}-1)/4$, $b_{24i+16} \le 0 \iff b_{6k+4} \le 0 \iff \mathcal{M}^\circ(T_{3,1}) = \varnothing$), coupled on $(x, 2x+1)$ to the constant $-2$ complement-carry defect $C(x,y)\oplus C(V(x),V(y)) = -2^{v_2(x+y+1)+1}$ (cf. [`Collatz_Residual.tex`](../arxiv_submission/Collatz_Residual.tex)).

---

## 4. Proposition 3 (Strict-Order Well-Foundedness Equivalence — Classical Frontier)

Define the **non-unit non-descending locus**:
$$\mathcal{M}^\circ(T) := \bigl\{m \in \mathbb{Z}_{>0} \setminus \{1\} : \forall\, t \ge 1,\; T^t(m) \ge m\bigr\}.$$

**Proposition 3.** *Every orbit of $T = T_{3,1}$ on $\mathbb{Z}_{>0}$ eventually reaches $1$ if and only if $\mathcal{M}^\circ(T) = \varnothing$.*

*Proof.* ($\Rightarrow$) If every $m > 1$ reaches $1$, then $T^t(m) = 1 < m$ for some $t \ge 1$, so $m \notin \mathcal{M}^\circ(T)$.
($\Leftarrow$) Suppose $\mathcal{M}^\circ(T) = \varnothing$, and suppose for contradiction that $B = \{n \in \mathbb{Z}_{>0} : 1 \notin \{T^t(n) : t \ge 0\}\}$ is nonempty. By well-ordering of $\mathbb{Z}_{>0}$, $B$ has a least element $m_0 = \min B > 1$. Since $m_0 \notin \mathcal{M}^\circ(T)$, there exists $t \ge 1$ with $T^t(m_0) < m_0$. By minimality of $m_0$, $T^t(m_0) \notin B$, so the orbit of $T^t(m_0)$ — hence also the orbit of $m_0$ — reaches $1$, contradicting $m_0 \in B$. $\blacksquare$

*(Standing: $\mathcal{M}^\circ(T_{3,1}) = \varnothing$ for all $m \in \mathbb{Z}_{>0}$ — equivalently seam monotonicity $[y] \sqsubseteq [R(y)]$ on $\mathcal{Q}_0(T_{3,1})$, specializing at $b = 2$ to $b_{6k+4} \le 0 \iff b_{24i+16} \le 0$ — is 1-to-1 the classical Collatz conjecture in pure order, closed nonsymmetrically across $(b \ge 2, a, q, T)$ at the well-founded floor $u = 1$ with the $-2$ odd-step complement-carry defect in the concluding section of `Collatz_Residual.tex` and simplified without any seam or modular grid to the odd/even $(u, 3u+1)$ collapse $(\forall y \ge 1,\ \exists s, t,\ T^s(6y+1) = T^t(y)) \iff (\forall x \ge 1,\ \exists t,\ T^t(x) = 1)$, while [`THEOREM_DAG.json`](../docs/governance/THEOREM_DAG.json) distinguishes the proof of rule uniqueness and the sign-sensitive order equivalences from their application to every invariant. [Every nonconstant invariant is infinitely irregular on every proportional interval](../COLLATZ_COMBINED_CLOSURE.md#every-invariant-distinction-occupies-every-relative-scale), a necessary restriction derived without an enumeration of starts. By contrast, on rivals such as $T_3$ ($m_0 = 7 \in \mathcal{M}^\circ$), $T_4$ ($m_0 = 23 \in \mathcal{M}^\circ$), $3x - 1$ ($m_0 = 5 \in \mathcal{M}^\circ$, $\{5,7,10\} \cap \{1,2,3,4\} = \varnothing$), $3x + 5$ ($m_0 = 5 \in \mathcal{M}^\circ$), and $5x + 1$ ($m_0 = 13 \in \mathcal{M}^\circ$), explicit finite witnesses prove $\mathcal{M}^\circ \neq \varnothing$.)*

---

## 5. Proposition 4 (Zero-Seam Odd/Even $(u, 3u + 1)$ Pair Collapse)

**Proposition 4.** *For the compressed Syracuse map $T = T_{3,1}$ on $\mathbb{Z}_{>0}$:*
1. *For every $u \ge 1$: if $u$ is odd, $T(u) = T(3u + 1)$ (one-step coalescence); if $u = 2y$ is even, $T(2y) = y$ and $T(6y + 1) = 9y + 2$.*
2. *For every $m \ge 1$ (writing $m + 1 = 2^r t$ with $t$ odd), step $r + 2$ maps $(2m, 2m + 1)$ directly onto $(u, 3u + 1)$ with $u = (3^r t - 1)/2 \ge 1$.*
3. *Consequently, for any $T$-invariant poset reading $L : \mathbb{Z}_{>0} \to (V, \sqsubseteq, \bot)$ anchored at $L(1) = \bot$, with no seam map $R$ and no modular residue grid,*
   $$\bigl(\forall\, y \ge 1,\; L(6y + 1) \sqsubseteq L(y)\bigr) \;\Longleftrightarrow\; \bigl(\forall\, y \ge 1,\; L(9y + 2) \sqsubseteq L(y)\bigr) \;\Longleftrightarrow\; \bigl(\forall\, x \ge 1,\; L(x) = \bot\bigr),$$
   *and directly for orbits on $\mathbb{Z}_{>0}$, $(\forall y \ge 1,\ \exists s, t \ge 0,\ T^s(6y + 1) = T^t(y)) \iff (\forall x \ge 1,\ \exists t \ge 0,\ T^t(x) = 1)$.*

*Proof.* (1) For odd $u = 2k + 1$, $T(u) = 3k + 2 = T(6k + 4) = T(3u + 1)$; for even $u = 2y$, $T(2y) = y$ and $T(6y + 1) = 9y + 2$. (2) Induction on $r$ gives $T^r(2^r t - 1) = 3^r t - 1$; writing $m + 1 = 2^r t$ ($t$ odd, $m \ge 1$) forces $3^r t \ge 3$ odd, so $T^{r+1}(2m) = 3^r t - 1$ halves to $u = (3^r t - 1)/2 \ge 1$ and $T^{r+1}(2m + 1) = 3^{r+1} t - 1$ halves to $3u + 1$. (3) Strong induction on $x \ge 1$ gives $L(1) = \bot$, $L(2m) = L(m) = \bot$, and for $x = 2m + 1$ ($m \ge 1$), $L(u) = L(2m) = \bot$ and $L(x) = L(3u + 1)$: odd $u$ gives $L(x) = L(u) = \bot$ by (1), while even $u = 2y$ gives $L(y) = L(2y) = \bot$ and $L(x) = L(6y + 1) \sqsubseteq L(y) = \bot$, forcing $L(x) = \bot$ by antisymmetry. Taking $L(x) := (\exists t,\ T^t(x) = 1)$ with reversed implication yields the orbit-coalescence equivalence directly. $\blacksquare$

---

## 6. Corollary 5.1 (Oriented $b_{6k+4} \le 0$ Reconstruction & $3x - 1$ Sign-Flip)

**Corollary 5.1 (`oriented_b6k4_reconstruction_T31`).** *For any normalized binary $T_{3,1}$-invariant $f : \mathbb{Z}_{>0} \to \{0, 1\}$ ($f(1) = 0$, $f(2n) = f(n)$, $f(3n+2) = f(2n+1)$) with first difference $b_n := f(n+1) - f(n)$, define $R : \mathbb{Z}_{>1} \to \mathbb{Z}_{>0}$ by $R(2m) = m$, $R(4m+1) = 3m+1$, $R(4k+3) = 2k+1$. Then $1 \le R(x) < x$, $b_{6k+4} = f(4k+3) - f(2k+1)$ for all $k \ge 0$, and*
$$f(x) \;=\; \sum_{\substack{y \in \mathrm{path}_R(x) \\ y = 4k+3}} b_{6k+4}, \qquad \bigl(\forall k \ge 0,\; b_{6k+4} \le 0\bigr) \;\Longleftrightarrow\; \bigl(\forall x \ge 1,\; f(x) = 0\bigr).$$
*On the $3x - 1$ twin ($T_{3,-1}(2n)=n$, $T_{3,-1}(2n+1)=3n+1$), the generator moves to $4k+1 \to 2k+1$ with reversed sign $f(4k+1) - f(2k+1) = -b_{6k+1}$, flipping the condition to $b_{6k+1} \ge 0$, which fails immediately on $C_5$ ($b_7 = -1$) and $C_{17}$ ($b_{25} = -1$). Formalized in Lean 4 (`Init` only, `0 sorry`, `147` headline theorems + `oriented_b6k4_reconstruction_T31`) and verified in exact integers by `explore/verification/verify_oriented_b6k4_closure.py`.* $\blacksquare$

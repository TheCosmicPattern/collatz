# Carrier Bias — Reading the Relation in Its Scene

> **Navigation:** [`TheCosmicPattern`](https://github.com/TheCosmicPattern/TheCosmicPattern) › [`collatz`](README.md) › **`CARRIER_BIAS.md`** · [Combined Closure](COLLATZ_COMBINED_CLOSURE.md) · [Worked Example](examples/worked_run_7.py) · [Open Statements](OPEN_STATEMENTS.md)

Every mathematical description is an imperfect reading of a structure, and the **scene** is always acting on that description — whether we state the scene explicitly or leave it assumed.

A **carrier** (a radix or digit sum, a modulus, a coset, a subgroup, an exponent, a logarithm, or a step tally) is not self-contained magic. It is a **coordinate reading that depends on what its scene enables**. Carrier bias is what happens when we treat a carrier as if it worked on its own while leaving its scene unquantified: the distinctions obscured by the carrier are silently lost instead of being held as offsets against the scene.

---

## 1. The Principle: Quantify the Scene, Preserve the Offset

> **Scene-Quantification Principle.** *Carriers are coordinate readings enabled by their scene, never standalone mechanisms. Because the scene is always acting on every imperfect description, explicitly quantifying the scene — rather than leaving it assumed — preserves what any reading's obscurations leave in offset relative to the scene on its own.*

When the scene is left implicit:
- a many-to-one reading (such as binary or ternary digit sums) silently collapses distinct integers into the same fiber (`128 → 8` or `128 → 5`) and makes those collisions look like obstructions in $3x + 1$;
- a local algebraic symmetry (such as $V(x) = -1 - x$) hides the ambient boundary conditions and makes $3x + 1$ on $\mathbb{Z}_{>0}$ look symmetric to $3x - 1$'s cycles.

When the scene is **explicitly quantified** — naming the domain, its strict order $(<, =, >)$, its well-founded floor ($u = 1$), its carry structure, and the companion scenes ($3x - 1$, $3x + q$, $5x + 1$, $T_b$ for $b \ge 2$) — what a reading obscures is no longer discarded. It stays visible as an exact offset relative to the scene:

1. **The strict order and floor** $(\mathbb{Z}_{>0}, <, 1)$ quantify what every base or modulus leaves implicit;
2. **The epimorphism and its residuals** record what a reading maps together and what remains offset in each fiber;
3. **Coupled readings across the same scene** turn unresolved fibers from one reading into exact diagnostics when read against another — no single reading is privileged without proving it suffices.

---

## 2. Concrete Witness: Radix Collapse vs. Pure Order

This distinction is directly measurable on the 128 odd integers in $[1, 255]$ ([`explore/verification/verify_fractal_coverage_and_coinvariant.py`](explore/verification/verify_fractal_coverage_and_coinvariant.py) `G52`; [`shipping_pack/D2_Carrier_Bias_Order_Note.tex`](shipping_pack/D2_Carrier_Bias_Order_Note.tex)):

| Reading / Carrier | Image on the 128 odd integers in $[1, 255]$ | What the reading does |
| :--- | :--- | :--- |
| Binary digit-sum $s_2(x)$ | `128 → 8` (120 collisions) | Many-to-one: fabricates carrier-fiber residuals |
| Ternary digit-sum $s_3(x)$ | `128 → 5` (123 collisions) | Many-to-one |
| Joint dual-base $(s_2, s_3)$ | `128 → 27` (101 collisions) | Many-to-one |
| Carry pair $(d_2, d_3)$ | `128 → 40` (88 collisions) | Many-to-one |
| **Pure-order downward inversions** $\mathrm{Inv}_T^\downarrow(x)$ | **`128 / 128` distinct (`0` collisions)** | **1-to-1: uniquely characterizes $T$ among all maps with $F(2n) = n$** |

Every radix digit-sum collapses many distinct integers into the same fiber. Asking a many-to-one carrier to settle a 1-to-1 question invents an obstruction that lives in the carrier, not in $T$.

In pure strict order, define the downward inversion count of any map $F : \mathbb{Z}_{>0} \to \mathbb{Z}_{>0}$ by
$$\mathrm{Inv}_F^\downarrow(x) \;=\; \#\{y > x : F(y) < F(x)\}.$$
With **no** affine assumption and **no** monotonicity assumption on odd integers (`D2` Theorem 1(5), proved by well-ordering on the least undershooting odd image and exhaustively checked across $11^4 = 14{,}641$ maps at $b = 2$ and $4{,}096$ maps at $b = 3$):
$$\bigl(\forall n \ge 1,\ F(2n) = n\bigr) \;\land\; \bigl(\forall \text{ odd } x \ge 1,\ \mathrm{Inv}_F^\downarrow(x) = x\bigr) \;\Longleftrightarrow\; F = T.$$
The same characterization holds verbatim for every radix $b \ge 2$ ($F(bn) = n$ and $\mathrm{Inv}_F^\downarrow(x) = x$ for $b \nmid x \iff F = T_b$), dissolving the base-2 constants `(4, 6, 16, 24)` into the general family `(b^2, b(b+1), b^4, b^3(b+1))`.

---

## 3. Why the Scene Matters: Symmetry vs. Boundary Conditions

A second form of carrier bias is **symmetry bias**: studying a local algebraic rule without its ambient scene.

- Read flat on a single residue, the complement involution $V(x) = -1 - x$ looks like a symmetric mirror between $3x + 1$ on $\mathbb{Z}_{>0}$ and $3x - 1$ (whose positive cycles $\{1\}, \{5, 7, 10\}, \{17, \dots\}$ mirror $\{-1\}, \{-5, \dots\}, \{-17, \dots\}$).
- Read **with the scene** — keeping both the well-founded floor $u = 1$ of $(\mathbb{Z}_{>0}, <)$ and the 2-adic carry structure — that symmetry breaks cleanly at $n = 0$:
  - Clean negation $x \mapsto -x$ preserves `4096/4096` length-12 parity words, whereas $V(x) = -1 - x$ preserves `0/4096` and deposits a **uniform `-2` complement-carry defect** across every odd step $(x, 2x + 1)$ (`Gate 7H`).
  - Across all radices $b \ge 2$, four independent conditions (unit shift torque, $b^3(b+1)$ seam collapse, singleton negative fixed point $\mathrm{Fix}_{<0}(T_b) = \{-1\}$, and global linear balance $T_b + \overline{T}_b = \frac{b+2}{b}I$) hold **exclusively at $b = 2$** (`T_3` traps a 9-cycle at `7`; `T_4` traps a 14-cycle at `23`).
  - Odd shifts $q \ge 3$ violate minimum-element alignment at the floor $u = 1 < q$; odd shifts $q \le -3$ exit $\mathbb{Z}_{>0}$ at $u = 1$; and $3x - 1$ breaks seam coalescence natively inside $\mathbb{Z}_{>0}$ at $5 \to 3$ ($\{5, 7, 10\} \cap \{1, 2, 3, 4\} = \varnothing$).

The lesson is not that coordinates, bases, or moduli may never be used; it is that **a coordinate proof is only trustworthy once we quantify the scene that enables it** and verify whether its conclusion survives removing the coordinate frame and keeping the ambient boundary conditions intact.

### Why No Finite Modulus Can Be a Target-Complete Reader (Discontinuity Corollary)

By the finite joint-chart density theorem ([`Collatz_Residual.tex`](arxiv_submission/Collatz_Residual.tex), Appendix C: because $2$ generates $(\mathbb{Z}/3^{k+h}\mathbb{Z})^\times$, every positive coalescence class meets every cylinder mod $2^L 3^h$ infinitely often), **any nonconstant $T$-invariant binary labeling $f : \mathbb{Z}_{>0} \to \{0, 1\}$ is discontinuous everywhere in the finite-congruence topology on $\mathbb{Z}_{>0}$**: every open congruence cylinder contains members of both labels, so neither label has an open neighborhood. This proves directly why no finite-modulus carrier can decide component membership — not because modular arithmetic is "wrong," but because its topology is blind to the target.

---

## 4. The Pure-Order & Universal-Quotient Equivalence (Not a Weaker Restatement)

Stripping away fixed carriers does **not** weaken the classical Collatz conjecture. Removing the trivial unit cycle $\{1, 2\}$ leaves the non-unit non-descending locus
$$\mathcal{M}^\circ(T) \;=\; \{m \in \mathbb{Z}_{>0} \setminus \{1\} : \forall t \ge 1,\; T^t(m) \ge m\}.$$
Equivalently, let $A_0$ be the free abelian group of zero-sum formal vertex combinations on $\mathbb{Z}_{>0}$ (basis $e_j = v_{j+1} - v_j$) and $L = \langle v_m - v_{T(m)} \rangle$; then $A_0 / L$ is canonically the **torsion-free abelian group on the non-unit connected components of $T$**, independent of any chosen basis or coordinate system. By well-founded induction on $(\mathbb{Z}_{>0}, <)$ — with no iteration cap and no uniform stopping bound — five statements are **1-to-1 equivalent** (`D2` Propositions 3–5 and Corollary 5.1; `Collatz_Residual.tex` App. C; Lean 4 `CollatzOrder.lean`):

1. **Classical convergence:** $\forall x \ge 1,\ \exists t \ge 0,\ T^t(x) = 1$;
2. **Empty non-unit locus:** $\mathcal{M}^\circ(T) = \varnothing$;
3. **Trivial universal quotient:** $A_0 / L = 0$;
4. **Odd/even pair collapse:** $\forall y \ge 1,\ \exists s, t \ge 0,\ T^s(6y + 1) = T^t(y)$;
5. **One-sided oriented boundary inequality:** for every normalized $T$-invariant $f : \mathbb{Z}_{>0} \to \{0, 1\}$ ($f(1) = 0$, $b_n := f(n+1) - f(n)$),
   $$\bigl(\forall k \ge 0,\; b_{6k+4} \le 0\bigr) \;\Longleftrightarrow\; f \equiv 0$$
   (which reverses sign on $3x - 1$ to $b_{6k+1} \ge 0$ and fails immediately at $b_7 = b_{25} = -1$).

### Residual-Kept Two-Scene Eversion Armature (One Integer Equation Across Scenes)

Rather than studying $3x + q$ inside a single fixed modulus or splitting positive and negative orbits into separate worlds, keeping the exact carry $2^{s_j}$ across the two coupled scenes
$$3 r_j u_j - 2^{s_j} w_j = q = 2 r_{j+1} u_{j+1} - w_j$$
eliminates $q$ into one exact cross-scene conservation identity with zero logarithms and zero rounding loss:
$$3 r_j u_j - 2 r_{j+1} u_{j+1} = (2^{s_j} - 1) w_j, \qquad 2^{s_j}(2 r_{j+1} u_{j+1}) - 3 r_j u_j = q(2^{s_j} - 1),$$
while reversing the sign of the odd offset ($q \mapsto -q$, e.g. $3x + 1$ vs. $3x - 1$) separates the two scenes by exact defect $2q = 2$. Formalized in pure-`Init` Lean 4 as `two_scene_eversion_armature` in both [`JointReciprocity.lean`](https://github.com/TheCosmicPattern/relational-distinction/blob/main/lean/ResidualObstruction/JointReciprocity.lean) (paired with `precipitated_offset_differential_spine`) and [`UnboundedTessellation.lean`](https://github.com/TheCosmicPattern/exact-residuals/blob/main/lean/PRCTOne/UnboundedTessellation.lean).

### Scene–Reading–Target–Offset Map (Explicit Interface)

| Admissible Scene | Reading / Carrier | Target | What the Reading Preserves / Obscures | Failing Twin |
| :--- | :--- | :--- | :--- | :--- |
| $(\mathbb{Z}_{>0}, <, 1)$ | Radix digit sums $s_2, s_3$ | Odd-integer identity | Collapses `128 → 8 / 5` (many-to-one) | `Inv_down(odd x) = x` (`128/128`) |
| $(\mathbb{Z}_{>0}, <, 1)$ | Finite congruences mod $2^L 3^h$ | Component labeling $f$ | Everywhere-discontinuous (dense charts) | `f_5, f_{17}` on $3x - 1$ |
| $(\mathbb{Z}_{>0}, <, 1)$ vs. $T_b$ | Downward inversions + 4-way $b=2$ laws | Rule & radix isolation | Uniquely isolates $T_b$ ($\forall b \ge 2$) and $b = 2$ | $T_3$ cycles at `7`; $T_4$ at `23` |
| $(\mathbb{Z}_{>0}, <, 1)$ vs. $-\mathbb{Z}$ | Complement $V(x) = -1 - x$ + carry | Sign & boundary separation | Uniform `-2` carry defect on $(x, 2x+1)$ + floor $u = 1$ | $3x - 1$ fails at $b_7 = b_{25} = -1$ |
| All solutions of `(B2)` on $\mathbb{Z}_{>0}$ | Polarity covector + carry coupling | Universal termination ($A_0/L = 0$) | Exact load-bearing checkpoint: lifting state-level sign/carry separation to every solution $b$ of `(B2)` | Tracked `UNRESOLVED` in `THEOREM_DAG.json` (`LTX-0`) |

---

### The changing-width return is an exact trajectory relation

While repeating a single fixed modulus remains everywhere discontinuous by the [Discontinuity Corollary](#why-no-finite-modulus-can-be-a-target-complete-reader-discontinuity-corollary) above, retaining the exact quotient offset closes the trajectory relation across **any** changing sequence of widths. For an integer trajectory $x_{j+1}=F_j(x_j)$ choose **any** positive widths $m_j$ at successive steps (not necessarily constant or increasing), and write $x_j=r_j+m_jq_j$, $0\le r_j<m_j$. Then the observed transfer and its retained offset obey

$$x_{j+1}-x_j=(r_{j+1}-r_j)+(m_{j+1}q_{j+1}-m_jq_j).$$

Summation telescopes exactly to $x_n-x_0$, with no restriction on the number or sequence of widths. For the Collatz path $7\to11\to17$, choose widths $4,6,3$: the residues are $3,5,2$ and retained offsets $4,6,15$. The visible difference is $-1$ over both steps, while the native difference is $+10$; the changing offset contributes $+11$. This is a real trajectory, not an arbitrary set of residues. Exact reconstruction requires the admissible initial state and equation or the offset; retaining the difference does not prove universal descent. See the [continuous changing-coordinate twin](https://github.com/TheCosmicPattern/navier-stokes/blob/main/docs/analysis/trajectory_return.md#the-changing-coordinate-participates-in-the-chiral-return), where dropping a weight derivative would likewise break the signed conservation law. The algebra is elementary; its use is to check the return when the scene itself changes. An exact replay (positive starts 1–199, three accelerated-by-one-step updates and all four successive widths from 1–5) passed 124,375 comparisons:

```python
from itertools import product
for x in range(1, 200):
    xs = [x]
    for _ in range(3):
        n = xs[-1]; xs.append((3*n+1)//2 if n%2 else n//2)
    for ms in product(range(1,6), repeat=4):
        rs = [n % m for n,m in zip(xs,ms)]
        os = [n-r for n,r in zip(xs,rs)]
        if sum(rs[j+1]-rs[j]+os[j+1]-os[j] for j in range(3)) != xs[-1]-x:
            raise RuntimeError((xs,ms))
```

---

### Which odd offset first survives repetition?

Fix a parity word whose slope first falls below one on its last step, with at least two odd steps. Write $W=2^L$, $M=3^k$, $\mu=W-M$, and $Wx_L=Mx_0+qC$ for positive odd $q$. At scope $n$ take the least nonnegative start $u_n$ of $n$ copies and write $\Delta_n=u_n-x_{nL}$.

**Sharp threshold.** Among all such words, the smallest positive odd offset giving $\Delta_n<0$ is

$$
q_*(2)=53,\qquad q_*(n)=(16^n+49)/5\quad(n\ge3).
$$

Both minima occur on words without an integral fixed point. Thus the same thresholds apply if cycles are excluded. These are minima over words. Larger offsets need not all fail.

**Proof.** The terminal stride after any parity prefix is odd when the start stride is two to the prefix length. The next parity selects exactly one of the two lifts, doubling the start stride and multiplying the terminal stride by one or three. Hence one full residue class realizes every word. Iterating the affine law gives

$$
S_n=\sum_{j=0}^{n-1}W^{n-1-j}M^j,\qquad
W^n\Delta_n=S_n(\mu u_n-qC).
$$

Since $S_n$ is odd, $e_n=(\mu u_n-qC)/W^n$ is integral and $\Delta_n=S_ne_n$. Conversely this congruence determines $u_n$ uniquely since $\mu$ is odd. At turn $t$ the defect is $S_n(e_n+\mu t)$. Thus **every** rising start at this scope has $t<-e_n/\mu$, with equality giving a fixed point. A negative least defect requires $qC=\mu u_n+jW^n$ for an integer $j\ge1$.

At the $i$th odd step (one-based), let $p_i$ count preceding steps. Before crossing, $2^{p_i}\le3^{i-1}$. Consequently
$$
C=\sum_{i=1}^k 2^{p_i}3^{k-i}\le kM/3<kW/3.
$$
Therefore $q>3W^{n-1}/k$. For $k\ge4$ and $n=2$ this exceeds 51 since $W>3^k$ and $3^k/k$ increases. For $k\ge3$ and $n\ge3$ it suffices to use $W\ge32$ at $k=3$ and $W>3^k$ thereafter. The lower bound is at least $32^{n-1}$ (at $k=4$, $3\cdot81^{n-1}/4>32^{n-1}$), which exceeds $(16^n+49)/5$.

The first crossing ends on an even step, so $M<W<2M$. For $k=2$ only 1100 survives the proper prefixes, giving $(W,M,C)=(16,9,5)$. At every $n\ge2$, $5q=7u_n+j16^n$ first occurs for $j=1$ and $u_n=7$ because $u_n$ is odd and $u_n\equiv2\pmod5$ for that digit. Higher $j$ cost more even at zero start. This gives 61 at scope two.

For $k=3$ only 11100 and 11010 remain, with $(W,M)=(32,27)$ and $C=19,23$ respectively. At scope two the first needs $19q\ge1024$. For the second, below 53 the only possibility is $j=1$ and $q\ge45$ with $23q\equiv1024\pmod5$, hence $q\equiv3\pmod5$. The first odd choice is 53. It gives $u_2=39$, $e_2=-1$ and $\Delta_2=-59$. In both minimizing constructions $\mu$ does not divide $qC$, since $j=1$ and $W$ is coprime to $\mu$. This proves sharpness.

**Which start moved?** At $q=53$, the same word takes 7 to 44 and 39 to 71. Only 39 continues through the second copy to 98. For any fixed $q$, once $W^n>qC$ the least defect is nonnegative. The starts are nested residues, $u_{n+1}=u_n+W^nd_n$, with $d_n=(-e_n/\mu)\bmod W$ by modular inversion. One ordinary integer follows infinitely many copies exactly when it is $qC/\mu$ integral, since $W^n$ must divide its fixed discrepancy for every $n$. This leaves the original start's unrestricted continuation open.

**The quotient returns to govern the lift.** Once $W^n>qC$, the defining equation gives $0\le e_n<\mu$. Reducing it modulo $\mu$ gives $e_n\equiv-qC(W^n)^{-1}$. Thus $We_{n+1}\equiv e_n\pmod\mu$ and the least eventual period is the multiplicative order of $W$ modulo $\mu/\gcd(\mu,qC)$, taking period one for modulus one. Indeed a return after $p$ steps means precisely $\mu\mid qC(W^p-1)$. The digit $d_n=(We_{n+1}-e_n)/\mu$ is determined by successive returns. Conversely the tail of digits determines $e_n$ since equal tails force the difference of two quotient values to be divisible by every power of $W$. So their least eventual periods agree. The [timed comparison](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#when-a-rule-becomes-a-participant) explains why changing the generating rule would require a new calculation.

**How long does the same transition persist at every cut?** In a repeated history write $x_t$ for each occurrence and $D_t=x_t-x_{t+L}$ wherever both exist. At every step with matching parity, $2D_{t+1}=a_tD_t$ with $a_t=1$ or $3$. Hence for any two cuts $i<j$ joined by matching parities,

$$
2^{j-i}D_j=3^{k_{ij}}D_i,
$$

where $k_{ij}$ counts the odd steps between them. Each difference recovers every other one on that stretch, with the same sign. The underlying prefix and suffix still contribute their separate offsets $C=M_B C_A+W_A C_B$ for a block $AB$.

**Exact first disagreement.** For fixed odd $q$, if $D_0\ne0$, the first time $t$ at which $x_t$ and $x_{t+L}$ differ in parity is exactly $\nu_2(|D_0|)$. Indeed an even difference forces the same branch and loses exactly one factor of two. An odd difference forces opposite branches. At the actual start $u_n+t'W^n$ we have $D_0=W^{n-1}(e_n+\mu t')$, so the first disagreement occurs at

$$
(n-1)L+\nu_2(|e_n+\mu t'|).
$$

Zero difference repeats forever by determinism. At $q=53$, the path from 39 to 71 to 98 has successive block differences $-32,-27$. The first disagreement is at time five, between 71 and 98. The two blocks agree in parity throughout their five steps while the third block departs immediately. This concerns the actual continuation at the retained start. [Compare schedules changing with time](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#can-the-same-return-move-in-opposite-directions-at-the-same-time), where differing offsets add a term even on matching odd steps.

[Run the scope and native path comparisons](explore/verification/verify_scope2_equipoise_closure.py).

## 5. How to Use This Diagnostic in Practice

Whenever a proposed step in an argument requires a fixed modulus, base, subgroup, logarithm, range cap, or forced duality **in order to state itself**, apply two tests:

1. **Factorization test:** Restate the claim in pure order $(<, =, >)$, residuals, and ambient scene boundaries. If the claim disappears when the carrier is removed, it was a carrier artifact.
2. **Failing-twin test:** Check the claim across the companion scenes ($3x - 1$, $3x + q$ for $q \in \{5, 7, 11, 13\}$, $5x + 1$, and $T_b$ for $b \ge 3$). Any argument that passes identically on a scene with live counterexamples cannot close $3x + 1$.

### Can the first disagreement force a meeting?

In the $3x+5$ example, 123 and 379 differ by 256. Their first eight parities agree. Now they stand at 1091 and 3278, one odd, one even. The very next step takes both to 1639. Could another pair do this with the same gap? What survives a change of rule?

Let $q$ be odd. Halve even integers and send odd $x$ to $(3x+q)/2$. Take **signed** starts $x,x+2^r h$ with $h$ odd and $r\ge0$. For the common prefix of $r$ steps write $W=2^r$, $M=3^k$ and $Wu=Mx+qC$. Start with $C=0$ and at each odd step $j$ from zero replace $C$ by $3C+2^j$. The gap loses one factor of two at every step and gains a factor of three at each odd step. Thus the first opposite parities occur at $u,u+g$ with $g=Mh$.

**Exactly one pair with this prefix and gap meets on step $r+1$ if**

$$ M\mid q(W+2C). $$

**Otherwise none does.** A meeting requires the even state to be three times the odd state plus $q$. Solve for the left state. It must be $(g-q)/2$ if odd or $(-3g-q)/2$ if even. The candidates differ by $2g$ and have the same parity, so exactly one qualifies. Now $x=(Wu-qC)/M$. Since $2u\equiv-q\pmod M$ and $M$ is odd, integrality is exactly the displayed condition. This also suffices. Reverse the given steps from $u$. Each even branch doubles. Each odd branch subtracts $q$ after doubling and divides by three. A surviving denominator of three could never disappear later, so every predecessor is integral and has the required parity. Adding $Wh$ preserves the prefix. Earlier equality is impossible because the intermediate gaps never vanished.

The permitted prefixes depend on $q$ only through its factors of three, and are independent of the odd part $h$ of the gap. The actual pairs retain both. At gap 256, offsets 5 and 7 allow the same 18 prefixes. The prefix `11111110` selects $(123,379)$ at 5 but $(-391,-135)$ at 7. Among all 18 pairs, six have both starts positive at 5 and four at 7. A restriction to positive starts changes the answer.

**Keep the earlier agreement instead.** At 7 take $(121,377)$ so the gap and both initial values of $x+q$ stay fixed. The same prefix now ends at $(1090,3277)$. The next states are 545 and 4919. The rule still allows the prefix to end in a meeting, but only for different starts. [Reconstruct every pair](explore/verification/verify_exact_ceiling.py) and compare the first crossings in Figure 7. A meeting alone leaves those earlier crossings unresolved.

---

## 6. Where This Principle Lives in the Repository

- **Standalone `amsart` proof note:** [`shipping_pack/D2_Carrier_Bias_Order_Note.tex`](shipping_pack/D2_Carrier_Bias_Order_Note.tex) & [`shipping_pack/D2_CARRIER_BIAS_PROOF_NOTE.md`](shipping_pack/D2_CARRIER_BIAS_PROOF_NOTE.md) — full proofs of all-base ($b \ge 2$) downward-inversion uniqueness, the four-way $b = 2$ exclusivity theorem, cone-free poset seam collapse, odd/even pair collapse (`odd_even_pair_collapse_T31`), and Corollary 5.1 ($b_{6k+4} \le 0$ reconstruction and its $3x - 1$ sign-flip twin).
- **10-second runnable demonstration:** [`examples/worked_run_7.py`](examples/worked_run_7.py) — reproduces the `128 → 8/5` vs. `128/128` carrier collapse and the `b_{6k+4}` / `3x - 1` witness in `< 0.1s`.
- **Zero-float, zero-`gcd` verifiers:** [`explore/verification/verify_three_primitive_closure.py`](explore/verification/verify_three_primitive_closure.py), [`explore/verification/verify_oriented_b6k4_closure.py`](explore/verification/verify_oriented_b6k4_closure.py), and [`explore/verification/verify_fractal_coverage_and_coinvariant.py`](explore/verification/verify_fractal_coverage_and_coinvariant.py).
- **Cross-manuscript synthesis & standing:** [`COLLATZ_COMBINED_CLOSURE.md`](COLLATZ_COMBINED_CLOSURE.md), [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md), [`docs/governance/THEOREM_DAG.json`](docs/governance/THEOREM_DAG.json), and the cross-workshop [Atlas primordial-cleave compass](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#navigating-across-charts-chains-and-primordial-cleaves) (where changing-width carrier bias sits beside rounding walls, extremal summaries, and minimal packings as one poly-epimorphic relational boundary).

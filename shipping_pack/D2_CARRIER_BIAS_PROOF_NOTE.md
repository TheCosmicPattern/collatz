# When do inversion counts determine a rule?

At 5 the image is 8. Five later inputs have smaller images. If someone told you this equality held at **every odd input**, could you reconstruct the rule? What if you knew it only up to a million?

This is the working guide to [D2](D2_Carrier_Bias_Order_Note.tex) ([compiled paper](https://thecosmicpattern.github.io/collatz/D2_Carrier_Bias_Order_Note.pdf)). The paper gives the proofs. The [oriented verifier](../explore/verification/verify_oriented_b6k4_closure.py) tests finite instances. From the repository root run

```sh
python3 -B -I explore/verification/verify_oriented_b6k4_closure.py
```

## 1. Setup: Affine Parity Maps & Pure-Order Inversions

Work on positive integers. Every even input halves. The odd rule for $T_{a,q}$ is $(ax+q)/2$, with $a,q$ odd, $a\ge3$ and $a+q\ge2$. Start with $a=3,q=1$.

Count a later input if its image is **strictly smaller**. At 5 the five inputs are 6, 8, 10, 12 and 14. Why exclude 16? It ties. Include earlier inputs with smaller images too and the rank is nine. The earlier inputs with larger images give the upward count, here zero.

## 2. Theorem 1 (Bound-Free Closed Form & Depth-1 Uniqueness of $3x + 1$)

<a id="proof-complete-bound-free"></a>

### Can a single wrong image escape the count?

For odd $x=2m+1$ write $v=T_{a,q}(x)$. Only the even inputs $2k$ with $m<k<v$ contribute to the downward count. There are $v-1-m$. Even inputs themselves have count zero. Summing at inputs through $2N$ gives $((a-1)N^2+(q-1)N)/2$.

Try $N=1,2$. The totals 1 and 4 determine $a=3,q=1$ within this family. The first total alone also fits $5x-1$. Without the affine assumption, agreement through any finite cutoff leaves a larger odd input free to move. Choose it beyond the cutoff with image above all the earlier images being tested and raise that image by one.

For the full statement even an arbitrary odd rule is forced. If an odd image undershoots its target, choose the **least such image**. No later odd input can land below it. The later even inputs alone give too few inversions. Once undershooting is excluded, any overshoot already gives too many even witnesses. The paper’s tail bound extends this argument to every base and quantifies the effect of a count error.

## 3. Theorem 2 (Radix Carrier Collapse vs. Pure-Order Injectivity)

Among the 128 odd integers below 256 the binary and ternary digit sums together give 27 pairs. Try 3 and 9. Both give $(2,1)$. Their downward counts are 3 and 9. Which question would the pair still answer perfectly? For instance it tells whether the input is a power of three.

## 4. Proposition 3 (Strict-Order Well-Foundedness Equivalence — Classical Frontier)

Suppose some orbit never reaches 1. The least such start cannot ever fall below itself. Conversely any start above 1 that never falls cannot reach 1. This equivalence leaves convergence open.

### Growth at every horizon and the continuation of 3

Change the odd rule to $(7x+1)/2$. Give an odd input five points and an even input minus three. A positive score at step $j$ guarantees that the iterate exceeds the start, since $7^3>2^8$.

At 3 the score stays positive through step 4096. Keep those same first steps by adding a multiple of $2^{4096}$ to the start. **Can we make the score fail before the first fall?** After the prefix the score is 4216. The earliest loss takes another 1406 halvings. The first possible descent takes 1696.

Cover the last 290 parity decisions. Every one of their $2^{290}$ continuations occurs, because the prefix multiplier is odd. Only the all-even continuation falls at step 5792. Change just the last decision. The two starts lose the score together, yet only one falls by that step. The start 3 itself already takes a different route at the second step after the prefix. Its divergence remains undecided.

## 5. Proposition 4 (Zero-Seam Odd/Even $(u, 3u + 1)$ Pair Collapse)

Return to $3x+1$. Try adjacent inputs 6 and 7. After four steps they stand at 4 and 13. These are $u$ and $3u+1$. If $u$ were odd, the pair would merge in one more step. Here $u=2y$ with $y=2$. Halve 4 to get 2 and ask whether 13 reaches the same orbit.

Write $m+1=2^rt$ with $t$ odd. The same calculation takes $(2m,2m+1)$ to $(u,3u+1)$ in $r+2$ steps for $u=(3^rt-1)/2$. If $6y+1$ and $y$ eventually meet for every positive $y$, induction now brings every positive input to 1. The two paths may have different lengths. Compare the [signed starts](../CARRIER_BIAS.md#can-the-first-disagreement-force-a-meeting) when both paths must have the same length.

## 6. Corollary 5.1 (Oriented $b_{6k+4} \le 0$ Reconstruction & $3x - 1$ Sign-Flip)

Give each orbit component a binary value $f$, with $f(1)=0$. Write $b_n=f(n+1)-f(n)$. The difference $b_{6k+4}=f(4k+3)-f(2k+1)$ compares a larger input with a smaller one. Reducing the first argument to the second makes a strictly decreasing path when joined with the ordinary halving and the two-step descent from $4k+1$. Summing the changes recovers $f$. If every change is nonpositive, every value vanishes. Test the indicator of never reaching 1. In the $3x-1$ comparison the sign reverses and the basins of 5 and 17 give failures at $b_7$ and $b_{25}$.

### Which oriented differences are free?

Keep all halving relations and just the odd equations through a cutoff. At 3075 the component containing 27 still has an independent choice. Insert 3077. The odd parts link $2051\to3077\to577$, joining the classes of 27 and 1. That choice disappears even though larger cutoffs can have more independent choices. Follow a fixed minimum as well as the count.

### Which progressions does a component meet?

For $3x+5$ the cycles through 1 and 19 are disjoint, yet a periodic invariant gives them the same value. Why? Doubling permutes the four units modulo five in one orbit. The paper derives the allowable periods and the test for an arbitrary progression. For $3x+1$ this recovers [Monks’s sufficiency theorem](https://monks.scranton.edu/content/pubs/SufficiencyRev4.pdf). Check which conclusion needs stabilization at *every* compatible address. Agreement at every positive integer alone is much cheaper.

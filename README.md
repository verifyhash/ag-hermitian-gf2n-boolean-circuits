# Algebraic-Geometry Zero-NOT Boolean Circuits and Explicit `(U, V, W)` Bilinear Decompositions for `GF(2^16)`, `GF(2^32)`, `GF(2^64)`, AES-GCM `GHASH` / RFC 8452 `POLYVAL` (`GF(2^128)`), and `GF(2^256)` at `AD = 1`

Twelve verified, zero-NOT, zero-XNOR, zero-dead-gate straight-line Boolean circuits over `{AND, XOR}` — paired with seven plain-text explicit `(U, V, W)` rank-$r$ bilinear tensor factorizations (`tensors/*.txt`) — instantiating **Chudnovsky–Chudnovsky algebraic-geometry interpolation** on maximal binary curves as concrete, algebraically proven `AND`-depth-1 (`AD = 1`) multipliers and optimal Itoh–Tsujii inverters across `GF(2^16)`, `GF(2^32)`, `GF(2^64)`, `GF(2^128)` (standard polynomial basis, exact **NIST SP 800-38D** AES-GCM `GHASH`, and **RFC 8452** AES-GCM-SIV `POLYVAL`), and `GF(2^256)`.

## Headline Results (`AD = 1`, Exact Algebraic Proofs up to All $2^{512}$ Input Pairs)

- **`GF(2^128)` AES-GCM `GHASH` (standard & NIST SP 800-38D) and RFC 8452 `POLYVAL` at `633` AND gates (`AD = 1`, `19,897–19,981` total gates, `GD = 24`):**
  - Constructed via Chudnovsky–Chudnovsky interpolation on the **genus-6 Hermitian curve $H_4 : y^4 + y = x^5$ over $\mathbb{F}_4$** with explicit shifted non-special divisor $G = 64 P_\infty + D_5$ ($\dim \mathcal{L}(G) = 64$, $\dim \mathcal{L}(2G) = 133$), evaluated across `4` affine $\mathbb{F}_4$-rational points $(0, y_0)$ to order 3 ($\mathbb{F}_4[x]/(x^3)$, `15` ANDs each), $P_\infty$ at order 1 (`3` ANDs), `30` degree-2 places ($\mathbb{F}_{16}$, `9` ANDs each), and `20` degree-3 places ($\mathbb{F}_{64}$, `15` ANDs each): $4 \times 15 + 1 \times 3 + 30 \times 9 + 20 \times 15 = 633$ AND gates, establishing the explicit constructive upper bound $\mu_2(128) \le 633$.
  - **Simultaneously improves all three circuit metrics** over our prior `GF(2^8)`-Lagrange release (`doi:10.5281/zenodo.25110182`, `744` AND / `31,987` total / `GD = 38`): **`-111` AND gates (`-14.9%`)**, **`-12,090` total gates (`-37.8%`)**, and **`-14` gate depth (`-36.8%`)**.
  - **`3.45x` fewer AND gates** than 7-level binary Karatsuba (`2,187` AND) and **`25.88x` fewer** than schoolbook (`16,384` AND).
- **`GF(2^64)` (`x^64 + x^4 + x^3 + x + 1`) at `297` AND gates (`AD = 1`, `5,835` total gates, `GD = 20`):**
  - Constructed on the **maximal genus-2 curve $C_2 : y^2 + y = x^5$ over $\mathbb{F}_{16}$** (`33` $\mathbb{F}_{16}$-rational points) with explicit shifted non-special divisor $G = 14 P_\infty + D_3$ ($\dim \mathcal{L}(G) = 16$, $\dim \mathcal{L}(2G) = 33$, full `33/33` evaluation rank over $\mathbb{F}_{16}$): $33 \times 9 = 297$ AND gates ($\mu_2(64) \le 297$).
  - Improves our prior `doi:10.5281/zenodo.25110182` (`360` AND / `7,940` total / `GD = 35`) across all three metrics: **`-63` AND gates (`-17.5%`)**, **`-2,105` total gates (`-26.5%`)**, and **`-15` gate depth (`-42.9%`)**. **`4.36x` fewer ANDs** than Bernstein's unreduced 64-bit `bbe251/64` (`1,296` AND, `https://binary.cr.yp.to`) and **`2.45x` fewer** than 6-level Karatsuba (`729` AND).
- **`GF(2^256)` (`x^256 + x^10 + x^5 + x^2 + 1`) at `1,340` AND gates (`AD = 1`, `79,237` total gates, `GD = 26`):**
  - Constructed on the **genus-28 Hermitian curve $H_8 : y^8 + y = x^9$ over $\mathbb{F}_2$** ($\mathcal{L}(283 P_\infty)$, $\dim \mathcal{L}(2G) = 539$), using `83` degree-6 places ($\mathbb{F}_{64}$, `15` ANDs each), `2` degree-3 places (`6` ANDs each), `3` degree-2 places (`3` ANDs each), `3` degree-5 places (`13` ANDs each), `1` degree-8 place (`24` ANDs), $(0,0)$ and $(0,1)$ to order 3 (`5` ANDs each), and $P_\infty$ (`1` AND): $83 \times 15 + 2 \times 6 + 3 \times 3 + 3 \times 13 + 24 + 5 + 5 + 1 = 1,340$ AND gates ($\mu_2(256) \le 1,340$).
  - **`-172` AND gates (`-11.4%`)** below a `GF(2^8)`-Lagrange tower (`63 * 24 = 1,512` AND), **`4.90x` fewer** than 8-level Karatsuba (`6,561` AND), and **`48.91x` fewer** than schoolbook (`65,536` AND). For context alongside elliptic Chudnovsky bounds in Ballet–Bonnecaze–Tukumuli (2016) and Ballet et al. (2021, Table 3) ($\mu_2^{\mathrm{sym}}(163) \le 906$, $\mu_2^{\mathrm{sym}}(233) \le 1,340$, $\mu_2^{\mathrm{sym}}(283) \le 1,668$), our Hermitian $H_8$ construction reaches `1,340` ANDs at the larger degree `256` (`5.234` AND/bit vs `5.751` AND/bit at `233`).
- **`GF(2^16)` (`60` AND, `AD = 1`) and `GF(2^32)` (`135` AND, `AD = 1`) — explicit zero-NOT circuit & `(U, V, W)` instantiations matching published upper bounds:**
  - `GF(2^16)`: constructed via $\mathbb{P}^1 / \mathbb{F}_4$ CRT over all `5` degree-1 places ($\mathbb{F}_4$, `3` ANDs each) and `5` irreducible degree-2 places ($\mathbb{F}_{16}$, `9` ANDs each): $5 \times 3 + 5 \times 9 = 60$ AND gates (`498` total, `GD = 15`), matching the published symmetric bilinear upper bound $\mu_2^{\mathrm{sym}}(16) \le 60$ (Cenk & Özbudak 2010; Ballet et al. 2021, Table 2).
  - `GF(2^32)`: constructed via $\mathbb{P}^1 / \mathbb{F}_{16}$ Lagrange interpolation (`15 * 9 = 135` AND gates, `1,704` total, `GD = 18`), matching the derivable upper bound $\mu_2(32) \le \mu_2(2)\,\mu_4^{\mathrm{sym}}(16) \le 3 \times 45 = 135$ (Ballet et al. 2021, Table 2).
- **Multiplicative inversions ($x^{2^m - 2}$, mapping $0 \mapsto 0$) via optimal Itoh–Tsujii addition chains with Frobenius-fused evaluation:**
  - `gf216_inv`: **`300` AND (`AD = 5`, `2,528` total, `GD = 78`)** — exhaustively proven over all `65,536` inputs.
  - `gf232_inv`: **`945` AND (`AD = 7`, `11,902` total, `GD = 128`)**.
  - `gf264_inv`: **`2,376` AND (`AD = 8`, `46,826` total, `GD = 163`)** — `-504` ANDs (`-17.5%`) vs `doi:10.5281/zenodo.25110182` (`2,880` AND).
  - `ghash_inv`: **`6,330` AND (`AD = 10`, `199,202` total, `GD = 239`)** — `-1,110` ANDs (`-14.9%`) and `-67,851` total gates (`-25.4%`) vs `doi:10.5281/zenodo.25110182` (`7,440` AND).
  - `gf2256_inv`: **`13,400` AND (`AD = 10`, `792,743` total, `GD = 263`)**.

## Complete Circuit and Explicit `(U, V, W)` Tensor Table

All metrics below are computed directly from `circuits/index.json` (`0` NOT gates, `0` XNOR gates, and `0` dead gates in every circuit):

| Circuit | I/O Bits | `#AND` | `AD` | Total Gates | `GD` | Explicit `(U, V, W)` Tensor | Curve / Construction | Verification |
| --- | :---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| `gf216_mul_min_and` | `32 -> 16` | **`60`** | **`1`** | `498` | `15` | `tensors/gf216_mul_r60.txt` | $\mathbb{P}^1 / \mathbb{F}_4$ CRT (`5x3 + 5x9`, matches $\mu_2^{\mathrm{sym}}(16)\le 60$) | EXACT ALGEBRAIC PROOF (all $2^{32}$ pairs) |
| `gf216_inv_min_and` | `16 -> 16` | **`300`** | **`5`** | `2,528` | `78` | — | 5-mult Itoh–Tsujii (`1,2,3,5,10,15`) | EXHAUSTIVE PROOF (all `65,536` inputs, `0->0`) |
| `gf232_mul_min_and` | `64 -> 32` | **`135`** | **`1`** | `1,704` | `18` | `tensors/gf232_mul_r135.txt` | $\mathbb{P}^1 / \mathbb{F}_{16}$ (`15 x 9`, matches $3\cdot\mu_4^{\mathrm{sym}}(16)\le 135$) | EXACT ALGEBRAIC PROOF (all $2^{64}$ pairs) |
| `gf232_inv_min_and` | `32 -> 32` | **`945`** | **`7`** | `11,902` | `128` | — | 7-mult Itoh–Tsujii (`1..31`) | 518 vecs (`0->0`, boundaries, `x*inv(x)==1`) |
| `gf264_mul_min_and` | `128 -> 64` | **`297`** | **`1`** | `5,835` | `20` | `tensors/gf264_mul_r297.txt` | $C_2: y^2+y=x^5 / \mathbb{F}_{16}$ (`33 x 9`) | EXACT ALGEBRAIC PROOF (all $2^{128}$ pairs) |
| `gf264_inv_min_and` | `64 -> 64` | **`2,376`** | **`8`** | `46,826` | `163` | — | 8-mult Itoh–Tsujii (`1..63`) | 518 vecs (`0->0`, boundaries, `x*inv(x)==1`) |
| `ghash_mul_std_min_and` | `256 -> 128` | **`633`** | **`1`** | `19,897` | `24` | `tensors/ghash_mul_std_r633.txt` | $H_4: y^4+y=x^5 / \mathbb{F}_4$ | EXACT ALGEBRAIC PROOF (all $2^{256}$ pairs) |
| `ghash_mul_nist_min_and` | `256 -> 128` | **`633`** | **`1`** | `19,981` | `24` | `tensors/ghash_mul_nist_r633.txt` | $H_4 / \mathbb{F}_4$ (NIST SP 800-38D) | EXACT ALGEBRAIC PROOF (all $2^{256}$ pairs + NIST TC2) |
| `polyval_mul_min_and` | `256 -> 128` | **`633`** | **`1`** | `19,928` | `24` | `tensors/polyval_mul_r633.txt` | $H_4 / \mathbb{F}_4$ (RFC 8452 `x^-128`) | EXACT ALGEBRAIC PROOF (all $2^{256}$ pairs + RFC 8452 App A) |
| `ghash_inv_min_and` | `128 -> 128` | **`6,330`** | **`10`** | `199,202` | `239` | — | 10-mult Itoh–Tsujii (`1..127`) | 518 vecs (`0->0`, boundaries, `x*inv(x)==1`) |
| `gf2256_mul_min_and` | `512 -> 256` | **`1,340`** | **`1`** | `79,237` | `26` | `tensors/gf2256_mul_r1340.txt` | $H_8: y^8+y=x^9 / \mathbb{F}_2$ | EXACT ALGEBRAIC PROOF (all $2^{512}$ pairs) |
| `gf2256_inv_min_and` | `256 -> 256` | **`13,400`** | **`10`** | `792,743` | `263` | — | 10-mult Itoh–Tsujii (`1..255`) | 518 vecs (`0->0`, boundaries, `x*inv(x)==1`) |

> **Total-gate vs. `#AND / AD = 1` trade-off note:** In Free-XOR MPC, garbled circuits, and leveled FHE, `#AND` and `AD` govern communication and multiplicative noise (`633` ANDs at `AD = 1` for `GF(2^128)` vs. `744` in our prior release `doi:10.5281/zenodo.25110182` and `2,187` in 7-level Karatsuba). When total gate count (`AND + XOR`) is the sole metric, Bernstein & Chou's binary-field multiplier (`9,062` total bit operations, SAC 2014 / ePrint 2014/729) and Bernstein's unreduced 64-bit `bbe251/64` (`1,296` AND / `3,682` total, `https://binary.cr.yp.to`) remain smaller in total XOR count. Note also that our factored evaluation–local–interpolation synthesis reduces total gate count by `26.5%–37.8%` and gate depth by `36.8%–42.9%` relative to our prior release `doi:10.5281/zenodo.25110182` while simultaneously cutting `#AND`.

## Plain-Text `(U, V, W)` Tensor Format (5-Line Verification)

Every file in `tensors/` lists `r` rank-1 bilinear terms `u_k v_k w_k` as fixed-width hexadecimal bitmasks (LSB-first) satisfying:

$$a \cdot b = \bigoplus_{k=1}^{r} \big(\langle u_k, a \rangle_2 \land \langle v_k, b \rangle_2\big) \cdot w_k$$

Any researcher can load and verify a tensor file in 5 lines of standard Python:

```python
triples = [tuple(int(x, 16) for x in ln.split()) for ln in open("tensors/ghash_mul_std_r633.txt") if not ln.startswith("#")]
def ag_mul(a, b):
    res = 0
    for u, v, w in triples:
        if ((a & u).bit_count() & 1) and ((b & v).bit_count() & 1): res ^= w
    return res
```

## Exact Algebraic Proof Over All $2^{2m}$ Input Pairs (up to $2^{512}$)

Because every `AD = 1` multiplier uses strictly `AND` and `XOR` gates with every `AND` multiplying one $a$-only linear wire by one $b$-only linear wire, every output bit is structurally guaranteed to compute a pure bilinear form $B_k(a, b)$ over $\mathbb{F}_2$. A bilinear form over $\mathbb{F}_2^m \times \mathbb{F}_2^m$ is uniquely determined by its $m^2$ standard-basis evaluations $(e_i, e_j)$ (`256`, `1,024`, `4,096`, `16,384`, and `65,536` basis pairs respectively). Checking both the structural bilinearity invariant and all $m^2$ basis pairs in `verify_ag_gf2n.py` — independently for both the `.slp` Boolean circuits and the `.txt` `(U, V, W)` factor tensors — constitutes an **exact mathematical proof over all $2^{32}$, $2^{64}$, $2^{128}$, $2^{256}$, and $2^{512}$ input pairs**.

In addition, `verify_ag_gf2n.py` checks:
- **NIST SP 800-38D GCM Test Case 2** (`GHASH = f38cbb1ad69223dcc3457ae5b6b0f885`) on `ghash_mul_nist_min_and`.
- **RFC 8452 Appendix A POLYVAL** (`f7a3b47b846119fae5b7866cf5e5b77e`) on `polyval_mul_min_and`.
- **Exhaustive `65,536 / 65,536` input proof** on `gf216_inv_min_and` (`0 -> 0` and $x \cdot x^{-1} = 1$).
- **518-vector verification** (`0 -> 0`, `1 -> 1`, boundary vectors, and 512 random nonzero inputs verifying $x \cdot x^{-1} = 1$) on `gf232_inv`, `gf264_inv`, `ghash_inv`, and `gf2256_inv` (vector-tested, not exhaustively proven).
- **Last-gate and tensor negative mutation controls** on all 12 circuits and all 7 tensor files.

## Field Polynomials and Conventions

- `GF(2^16)`: $x^{16} + x^5 + x^3 + x + 1$
- `GF(2^32)`: $x^{32} + x^7 + x^3 + x^2 + 1$
- `GF(2^64)`: $x^{64} + x^4 + x^3 + x + 1$
- `GF(2^128)` (`ghash_mul_std`, `ghash_inv`): $x^{128} + x^7 + x^2 + x + 1$
- `GF(2^128)` (`ghash_mul_nist`): NIST SP 800-38D bit-reflected order of $x^{128} + x^7 + x^2 + x + 1$
- `GF(2^128)` (`polyval_mul`): $a \cdot b \cdot x^{-128} \bmod (x^{128} + x^{127} + x^{126} + x^{121} + 1)$ (RFC 8452)
- `GF(2^256)`: $x^{256} + x^{10} + x^5 + x^2 + 1$

## Attribution and Prior Art

The theoretical Chudnovsky–Chudnovsky algebraic-geometry interpolation framework for linear-rank finite-field multiplication and its generalizations to higher-degree places, derivative (ramified) evaluations, and non-special divisors are established by Chudnovsky & Chudnovsky (1988), Shokrollahi (1992), Ballet (1999), Ballet & Rolland (2004), Cenk & Özbudak (2010), Randriambololona (2012), Cascudo, Cramer & Xing (2014), Rambaud (2014), Pieltant & Randriambololona (2015), Ballet, Bonnecaze & Tukumuli (2016), and surveyed with comprehensive finite-field tables in Ballet, Chaumine, Pieltant, Rambaud, Randriambololona & Rolland (*Russian Math. Surveys* 76(1):29–89, 2021, `arXiv:1906.07456`, Tables 2–3). Small-field bilinear upper bounds ($\mu_2(2) = 3$, $\mu_2(3) = 6$, $\mu_2(4) = 9$, $\mu_2(5) \le 13$, $\mu_2(6) \le 15$, $\mu_2(8) \le 24$) and truncated short-product bounds ($T(3) = 5$) are classical (Winograd 1977; Barbulescu, Detrey, Estibals & Zimmermann, WAIFI 2012). In particular, the published upper bounds $\mu_2^{\mathrm{sym}}(16) \le 60$ (Cenk & Özbudak 2010; Ballet et al. 2021, Table 2) and $\mu_2(32) \le 3\cdot\mu_4^{\mathrm{sym}}(16) \le 135$ (Ballet et al. 2021, Table 2) are matched here by explicit zero-NOT Boolean circuits and `(U, V, W)` decompositions, while for `GF(2^64)` (`297`), `GF(2^128)` (`633`), and `GF(2^256)` (`1,340`) this release provides explicit non-special divisor shifts, exact inverted evaluation–interpolation matrices, plain-text `(U, V, W)` rank-$r$ decompositions, factored Paar CSE (1997) `{AND, XOR}` netlists, and Itoh–Tsujii (1988) optimal-chain inverters.

## Verification

```bash
python3 verify_ag_gf2n.py
sha256sum -c SHA256SUMS
```

## References

- S. Winograd, *Some Bilinear Forms Whose Multiplicative Complexity Depends on the Field of Constants*, Mathematical Systems Theory 10(1):169–180, 1977.
- D. V. Chudnovsky and G. V. Chudnovsky, *Algebraic Complexities and Algebraic Curves over Finite Fields*, Journal of Complexity 4(4):285–316, 1988.
- M. A. Shokrollahi, *Optimal Algorithms for Multiplication in Certain Finite Fields Using Elliptic Curves*, SIAM Journal on Computing 21(6):1193–1198, 1992.
- S. Ballet, *Curves with Many Points and Multiplication Complexity in Any Extension of $\mathbb{F}_q$*, Finite Fields and Their Applications 5(4):364–377, 1999.
- S. Ballet and R. Rolland, *Multiplication Algorithm in a Finite Field and Tensor Rank of the Multiplication*, Journal of Algebra 272(1):173–185, 2004.
- M. Cenk and F. Özbudak, *On Multiplication in Finite Fields*, Journal of Complexity 26(2):172–186, 2010.
- H. Randriambololona, *Bilinear Complexity of Algebras and the Chudnovsky–Chudnovsky Interpolation Method*, Journal of Complexity 28(4):489–517, 2012.
- R. Bărbulescu, J. Detrey, N. Estibals, and P. Zimmermann, *Finding Optimal Formulae for Bilinear Maps*, WAIFI 2012 / IACR ePrint 2012/110.
- I. Cascudo, R. Cramer, and C. Xing, *Torsion Limits and Riemann–Roch Systems for Function Fields and Applications*, IEEE Trans. Inf. Theory 60(7):3871–3888, 2014.
- M. Rambaud, *Multiplication Formulae in Finite Fields via Algebraic Curves*, WAIFI 2014, LNCS 9061.
- J. Pieltant and H. Randriambololona, *New Uniform and Asymptotic Upper Bounds on the Tensor Rank of Multiplication in Extensions of Finite Fields*, Mathematics of Computation 84(294):2023–2045, 2015.
- S. Ballet, A. Bonnecaze, and M. Tukumuli, *On the Construction of Elliptic Chudnovsky-Type Algorithms for Multiplication in Large Extensions of Finite Fields*, Journal of Algebra and Its Applications 15(1):1650012, 2016.
- S. Ballet, J. Chaumine, J. Pieltant, M. Rambaud, H. Randriambololona, and R. Rolland, *On the Tensor Rank of Multiplication in Finite Extensions of Finite Fields and Related Issues in Algebraic Geometry*, Russian Mathematical Surveys 76(1):29–89, 2021 (`arXiv:1906.07456`).
- D. J. Bernstein and T. Chou, *Faster Binary-Field Multiplication and Faster Binary-Field MACs*, SAC 2014 / IACR ePrint 2014/729.
- D. J. Bernstein, *Batch Binary Edwards* (`bbe251`), CRYPTO 2009 (`https://binary.cr.yp.to`).
- T. Itoh and S. Tsujii, *A Fast Algorithm for Computing Multiplicative Inverses in $\mathrm{GF}(2^m)$ Using Normal Bases*, Information and Computation 78(3):171–177, 1988.
- C. Paar, *Optimized Arithmetic for Reed–Solomon Encoders*, IEEE ISIT 1997.
- NIST, *Recommendation for Block Cipher Modes of Operation: Galois/Counter Mode (GCM) and GMAC*, SP 800-38D, 2007.
- S. Gueron, A. Langley, and Y. Lindell, *AES-GCM-SIV: Nonce Misuse-Resistant Authenticated Encryption*, RFC 8452, 2019 (`POLYVAL`).
- VerifyHash, *AES-GCM GHASH (`GF(2^128)`), RFC 8452 POLYVAL, and `GF(2^64)` Zero-NOT Boolean Circuits at `AD = 1`*, `doi:10.5281/zenodo.25110182`, 2026.

## License

MIT License (see `LICENSE`).

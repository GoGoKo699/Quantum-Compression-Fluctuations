# The Bell threshold problem in the literature

[Project overview](../README.md) · [Mathematical results and proofs](../science/README.md) · [BibTeX](references.bib)

A maximally mixed source emits systems of dimension d. The encoder has free forward classical communication, no shared entanglement and a **hard limit** on the dimension of the quantum message. Each reference–output pair is tested against a fixed maximally entangled state. A block succeeds if at least the prescribed fraction of pairs pass. All d² − 1 orthogonal outcomes count as failures. The probability of success is the complement of the excess-distortion probability.

For a fixed rate R strictly between 0 and log₂ d, write `f*` for the best asymptotic **mean** pass fraction. The results here concern the best **probability** of reaching a threshold. They give the exponential rate at fixed thresholds above `f*` and the leading constant in the negative log probability at thresholds `f* + δ` when δ tends to zero and `n^(2/3) δ` tends to infinity. In that regime the scale is `n δ^(3/2)`. At `f* + c n^(−2/3)` for fixed positive c, the probability stays bounded away from both zero and one. These last bounds leave the exact limiting probability open.

## The main imported theorem

**Kun Fang, [Entanglement cost of quantum depolarization](https://arxiv.org/abs/2610.00187v2), version 2.** Two separate statements matter. The references below use the numbering of this revision.

| Passage | What it supplies |
| --- | --- |
| [Proposition B.1, Eqs. (58)–(59), p. 16](https://arxiv.org/pdf/2610.00187v2#page=16) | The induced Schatten u-to-v norm of a depolarizing channel tensored with any complex-linear map factors exactly for 1 ≤ u ≤ 2 ≤ v ≤ ∞. The one-site norm reduces to an optimization over vectors of the form (1, x, …, x), with 0 ≤ x ≤ 1. The traces are unnormalized. |
| [Corollary 5.2, Eq. (48), p. 12](https://arxiv.org/pdf/2610.00187v2#page=12) | The rate for mean distortion D is the isotropic entanglement of formation at overlap 1 − D. Inverting this curve gives the benchmark used here. |
| [Eqs. (9)–(11), p. 4](https://arxiv.org/pdf/2610.00187v2#page=4) and [Theorem A.1, Eqs. (49)–(52), p. 14](https://arxiv.org/pdf/2610.00187v2#page=14) | The convex envelope has a linear segment for d > 2. The symbol `f*` in Fang’s Eq. (11) denotes the join of the two branches. Here the benchmark depends on R. Appendix A identifies mean overlap with the complementary depolarizing energy. |

Under vectorization, multiplying the maximally entangled component of a pair by a positive factor greater than one acts on the coefficient matrix as a scalar multiple of a depolarizing channel. Proposition B.1 therefore controls an exponential moment of the **count** for arbitrary collective inputs. This is the key use of the norm result. The mean alone cannot determine this tail. For qubits, [King, Theorem 3, Eq. (36)](https://arxiv.org/pdf/1210.8412v1#page=9) already gives multiplicativity in the same exponent range for a unital qubit channel paired with a completely positive map.

The shape of the one-copy curve has an earlier history. [Terhal and Vollbrecht, Theorem 1](https://arxiv.org/pdf/quant-ph/0005062v1#page=3) reduced the isotropic entanglement of formation to a convex hull. [Fei and Li-Jost, pp. 2–3](https://arxiv.org/pdf/quant-ph/0602137v1#page=2) analyzed the curvature. [Wang, Mu, Vedral and Fan, Appendix D](https://arxiv.org/pdf/1504.03909v2#page=9) gave the general-dimensional envelope.

## Coding criteria and resources

| Primary source | Scope |
| --- | --- |
| [Devetak and Berger, Theorem 3](https://arxiv.org/pdf/quant-ph/0011085v3#page=13) | The isotropic qubit source with unrestricted classical side communication. The distortion criterion averages the single-pair entanglement infidelities. |
| [Wilde, Datta, Hsieh and Winter, Theorem 10](https://arxiv.org/pdf/1212.5316v3#page=6) and [Theorem 12](https://arxiv.org/pdf/1212.5316v3#page=9) | The regularized entanglement-of-formation formula for forward classical assistance and its isotropic qubit specialization. |
| [Dong, Song, Ye, Adesso and Wang, Theorem 4, Eqs. (11)–(12)](https://arxiv.org/pdf/2611.40180v2#page=4) | A one-copy mean-distortion formula for arbitrary memoryless qubit sources and qubit reconstruction. |
| [Datta, Renes, Renner and Wilde, §10 and Eq. (110)](https://arxiv.org/pdf/1304.2336v2#page=29) | The excess-distortion projector and finite-block bounds for the isotropic qubit source under **prior entanglement assistance**. Prior entanglement changes the resource constraint. |

The channel implementation step has an exact one-shot precedent. [Namiki, Eq. (5) and the construction on p. 3](https://arxiv.org/pdf/1307.2727v1#page=2) relates the Schmidt number of a channel’s Choi state to a bound on the rank of each Kraus operator in a suitable representation. [Farber and Gour, Lemma 6, Eq. (42)](https://arxiv.org/pdf/2610.14785v1#page=8) give the equivalent communication formulation. Each branch factors through a K-dimensional message, and free forward communication conveys the branch index. Their compression objective is global source fidelity.

For the present test, a K-dimensional message limits the Schmidt number across the reference–output cut to K. Conversely, averaging a candidate state over independent matched local unitaries on the pairs preserves the test and makes the reference marginal maximally mixed. This supplies the Choi marginal needed to apply the implementation result. Hence the coding optimum equals the unrestricted optimum over states of Schmidt number at most K.

## Classical concentration and the quantum converse

For diagonal qubit coefficient matrices, rank counts support points on the binary cube. The test counts nonidentity Fourier factors as failures. If E is a support set and k is the allowed number of failures, success is governed by the squared norm of the product of the support projection and the projection onto degrees at most k. Reversing the order leaves the norm unchanged by adjunction. This explains the direct relevance of bounds on how much of a low-degree polynomial’s energy can lie in E.

- [Polyanskiy and Samorodnitsky, Theorem 9, Eqs. (58)–(61)](https://arxiv.org/pdf/1606.07491v3#page=17) identify the sharp binary boundary for simultaneous concentration in a small set and a Fourier Hamming ball. The estimates on either side are exponential.
- [Kirshner and Samorodnitsky, Theorem 1.10, Eq. (10) and discussion](https://arxiv.org/pdf/1909.11929v1#page=14) bound individual Walsh levels and give matching Hamming spheres up to polynomial factors outside the oscillatory region. At exponent two this already determines the fixed-gap exponential rate in the binary diagonal problem. Polynomial factors can matter when the gap shrinks.
- [Weinberger, Theorem 1.9 and Proposition 1.10](https://arxiv.org/pdf/2610.12358v2#page=6) give a cube-root remainder in log support at fixed leakage and show uniform sharpness at one leakage level along a sequence of ambient dimensions at least k³. [Lemma 3.2 and Proposition 3.3](https://arxiv.org/pdf/2610.12358v2#page=13) exhibit the cubic moment balance behind the power 3/2. [Section 4](https://arxiv.org/pdf/2610.12358v2#page=15) constructs a smooth window of radial Krawtchouk coefficients. The fixed-leakage construction applies also when k grows proportionally to the dimension. The sharpness example uses a different regime.
- [Baik, Kriecherbauer, McLaughlin and Miller, §2.4.1](https://arxiv.org/pdf/math/0310278v1#page=34) identify the Krawtchouk weights in their discrete orthogonal polynomial framework. [Lemma 7.16, Eqs. (627)–(628)](https://arxiv.org/pdf/math/0310278v1#page=124) gives the local Airy-kernel asymptotics at a regular band edge next to a void. This is a precedent for the radial transition scale. A radial kernel calculation alone leaves the optimization over general coefficient matrices unresolved.
- [Gu and Polyanskiy, Theorem 1](https://arxiv.org/pdf/2005.05444v2#page=6) establish nonlinear logarithmic Sobolev inequalities for the classical Potts semigroup. These address entropy and energy on larger alphabets.
- [Beigi, Theorem 4](https://arxiv.org/pdf/2105.00462v2#page=6) relates rank to depolarizing energy for positive qubit operators. The [proof of Theorem 5, pp. 8–9](https://arxiv.org/pdf/2105.00462v2#page=8) bounds the low-Pauli-weight projection of a general operator using its rank. Before the proof specializes to the degree, its bound already implies exponential suppression at a fixed gap on the forbidden side. It leaves the matching exponent to be determined.

## Related entanglement tasks

The closest qubit formula occurs in [Gu, Wang and Qiu, Theorem 3, Eq. (7)](https://arxiv.org/pdf/2612.22293v1#page=3). With their phase-error probability set to 1 − f and their budget set to R, the binary Bell-mixture relative-entropy profile has the same expression as the qubit upper-tail exponent. Their [Eqs. (S120)–(S121)](https://arxiv.org/pdf/2612.22293v1#page=26) use an observable supported on the span of strings of two Bell phases. [Eq. (S337)](https://arxiv.org/pdf/2612.22293v1#page=55) gives the Hamming-sphere construction. The pass test here includes all three orthogonal qubit failure labels. Controlling their aggregate probability for arbitrary input matrices requires a converse on the full space.

Other recent results concern preparing a specified target or comparing entanglement costs. These distinctions matter when interpreting a fluctuation scale.

- [Lami, Li, Regula, Wang and Zhu, §IV, Eqs. (29)–(30) and Theorem 6](https://arxiv.org/pdf/2612.29274v1#page=13) compare the squared-fidelity dilution exponents of a joint state and the product of its prescribed marginals.
- [Goel, Theorem 1.5(3), Eq. (1.15)](https://hexagonmath.org/pdf/2612.02400v3#page=6) gives a single-letter dilution exponent for targets with one qubit subsystem. This citation is to the Hexagon preprint.
- [Adesso and Fang, Theorem 7, Eqs. (63)–(64)](https://arxiv.org/pdf/2612.26557v1#page=12) give a Gaussian correction for preparing full-rank qubit–qudit targets at fixed error and examples where collective decompositions improve on independent choices. Their [Appendix J, Eqs. (J6)–(J10)](https://arxiv.org/pdf/2612.26557v1#page=34) uses a polynomial test to control unusually high outcomes of a sum of supporting observables. The Gaussian correction concerns the cost of approximating a specified tensor power. In the present problem the output state can vary with the threshold.
- [Zhen and Wang, abstract and main result](https://arxiv.org/abs/2612.35180v1) prove strong superadditivity of entanglement of formation when one marginal has rank at most two or every vector in its support has Schmidt rank at most two. Their rank hypotheses concern a marginal or its entire support. Here a global Schmidt-number budget can grow exponentially with the block length.

These comparisons use the linked versions. The exact exponent, moving-threshold asymptotics and critical-window bounds each require their own argument. A fixed-threshold exponential rate by itself gives no uniform control of the probability in a shrinking window.

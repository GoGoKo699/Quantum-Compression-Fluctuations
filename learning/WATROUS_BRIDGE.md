# From Watrous to a Bell pass threshold

Alice has two qubits to compress into one qubit. She can send Bob as many classical bits as she likes. Each input is half of an entangled pair whose other half stays with an evaluator. After Bob decodes, the evaluator checks both pairs. How much can the chance of **two passes** change while the **mean number of passes** stays the same?

The [worked example](#two-uses-of-one-qubit) gives two exact answers at this small block length. The [30 milestones](MILESTONES.md) trace the larger question from individual pairs to optimal probabilities for long blocks. The [theorem and proofs](../science/README.md) specify the limits.

## Reading the anchor

The educational anchor is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018. The links below point into the author’s standard-layout manuscript, with page numbers relative to each chapter PDF. These short passages supply the conventions needed here.

| Project question | Passage in Watrous | Where it enters |
| --- | --- | --- |
| What vector does a matrix describe? | [§1.1.2, pp. 23–24, Eqs. (1.128)–(1.132)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf#page=23) | M03 and M14 use the operator–vector correspondence to calculate one pass. |
| How many coherent directions does that vector use? | [§1.1.3, Schmidt decompositions, p. 31](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf#page=31) | M04 and M12 convert a matrix rank into a physical constraint across two systems. |
| How large can a list of singular values look under a different norm? | [§1.1.3, Schatten norms, p. 32](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf#page=32) | M08 and M15 convert the message dimension into a factor in the moment bound. |
| Where does a channel appear in a state of the reference and output? | [§2.2.2, pp. 20–23, especially Eqs. (2.64)–(2.68)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=20) | M05, M06 and M12 relate a Choi operator to individual Kraus branches. |

The matrix identities below follow from these conventions. The step from one use to a sharp bound for all collective codes requires a separate [research theorem](#where-the-claims-come-from).

## The pair that tests the code

Let d be the dimension of one source symbol. The evaluator prepares a pair in the state

**|φ⟩ = (|00⟩ + |11⟩ + … + |d−1,d−1⟩)/√d.**

The first member is the reference. Alice gets the second. Tracing out the reference gives the maximally mixed state I/d. A device that simply prepares I/d would reproduce every measurement on that one subsystem. The evaluator can detect the lost correlations by testing the pair jointly.

The pass projector is Φ = |φ⟩⟨φ|. The failure projector I−Φ includes all d²−1 orthogonal directions. On n pairs, the score N counts passes. The projectors act on disjoint pairs and commute, so the count has a well-defined probability distribution even if the output pairs are entangled with each other.

The [model](../science/model.md) lets Alice send one quantum register and an unrestricted classical record to Bob. They begin with no shared entanglement. The entanglement between Alice and the inaccessible reference is part of the source. Bob cannot use it as an extra resource.

## One vector, two matrix conventions

Watrous maps a matrix unit with row i and column j to |i⟩⊗|j⟩. Here the first label of a coefficient matrix X is the reference, the second the output. Thus vec(X) has amplitude Xᵢⱼ on |i,j⟩. Three translations matter.

| Textbook object | Convention used here | Consequence |
| --- | --- | --- |
| vec(I) | √d times the unit vector of one Bell pair | Each overlap with the unit vector contributes a factor 1/√d. |
| Inner product of two operators | Tr(X†Y) with the ordinary trace | A unit bipartite vector has Tr(X†X) = 1. Its Schmidt amplitudes are the singular values of X. |
| Choi operator J of a channel | Divide J by the input dimension d^n and exchange its output-first order for reference-first order | The resulting state has trace one and reference marginal I/d^n. |

To see the transpose in the last row, call the input dimension D = d^n. A branch matrix B maps input i to a sum of output labels j with coefficients Bⱼᵢ. Acting on the second half of a maximally entangled input gives coefficient matrix Bᵀ/√D in reference-first order. The transpose interchanges the two labels. The squared norm of this vector is Tr(B†B)/D, which is the probability of that branch. Dividing the vector by the square root of this probability normalizes it when the probability is positive.

Suppose the encoder in one refined branch is A and the decoder is V. The matrix B = VA factors through a K-dimensional message. Its image has dimension at most K. The normalized vector therefore has at most K nonzero Schmidt amplitudes. Summing over all records gives a mixture of such vectors. The mixed density matrix itself may have many more than K nonzero eigenvalues.

There is a subtlety in reversing this argument. An arbitrary vector of the right Schmidt rank can have a nonuniform reference marginal, while a channel must leave the reference maximally mixed. Conjugate shifts and phases on each pair preserve the Bell projector. Averaging these rotations on a candidate vector makes the reference uniform and preserves the entire score law. One can then factor the resulting channel’s branch matrices through the message. The [finite-dimensional reduction](../science/model.md#the-exact-finite-dimensional-reduction) explains how to realize the average without asking the evaluator to operate on the reference.

## Two uses of one qubit

Take d = 2 and n = 2. Alice sends at most one qubit, so K = 2. Write input labels as two-bit strings x. All addition and subtraction in this example are bitwise modulo two.

First consider measuring the input in the computational basis and sending the result to Bob, who prepares the corresponding basis string. This uses no quantum message. Conditional on that string, each reference–output pair is |00⟩ or |11⟩. Each passes with probability 1/2, independently.

For the second code, Alice prepares a qubit in an equal superposition of the two labels for y = 00 and y = 11. Controlled by this qubit, she subtracts y from the input and measures the resulting string a = x−y. Alice sends a classically and the unmeasured qubit to Bob. For fixed a, Bob maps its two basis states to a and a+11. Those two strings are distinct, so this is an isometry.

Every a has probability 1/4 on the source purification. Conditional on a = 00, the reference and output together are in the state

**(|00⟩|00⟩ + |11⟩|11⟩)/√2.**

The other records shift both strings together. Such a shift preserves each Bell projector. To read off the count, regroup the four qubits into the two tested pairs. Let |φ₊⟩ and |φ₋⟩ be the sum and difference of |00⟩ and |11⟩, each divided by √2. The displayed state becomes

**(|φ₊⟩|φ₊⟩ + |φ₋⟩|φ₋⟩)/√2.**

Only |φ₊⟩ passes. The two passes now occur together, as do the two failures.

| Code | Zero passes | One pass | Two passes | Mean count |
| --- | ---: | ---: | ---: | ---: |
| Measure and send the string | 1/4 | 1/2 | 1/4 | 1 |
| Send the coherent support label | 1/2 | 0 | 1/2 | 1 |

Both codes obey the same upper limit on communication. The second doubles the all-pass probability, but its chance of at least one pass falls from 3/4 to 1/2. This is why the threshold belongs in the question. The example illustrates the [shift encoder](../science/model.md#a-direct-shift-encoder). The long-block construction chooses a much larger set of strings and different amplitudes.

## One rate in two units

The rate R counts qubits per source symbol, so the message consists of at most ⌊nR⌋ qubits. Its maximum dimension is K = 2^⌊nR⌋. The proofs use natural logarithms, with L = R ln 2 and ln K ≤ nL. A probability exponent reported in bits equals its value in nats divided by ln 2.

For a diagonal vector with amplitudes on |y,y⟩, rank counts its supported strings. A shell of weight j has exactly j nonzero coordinates and contains binom(n,j)(d−1)^j strings. When j/n is near r, its leading log size per symbol is

**U(r) = h(r) + r ln(d−1),** where **h(r) = −r ln r − (1−r) ln(1−r).**

The entropy term counts choices of positions. The second term counts choices of letters. The [packet proof](../science/packet.md#the-register-fits) uses the smaller prefactor in the actual shell size to fit the register even after rounding down the number of qubits.

## Why depolarization appears

For one pair, the Bell amplitude of vec(X) is Tr(X)/√d. Multiplying this by the Bell vector shows that projecting onto a pass sends X to P(X) = Tr(X)I/d. The projector satisfies P² = P. A weight of exp(s) on passes and one on failures therefore acts by the map

**Tₛ(X) = X + (exp(s)−1)P(X).**

After division by exp(s), this retains X with weight exp(−s) and replaces it by P(X) with the remaining weight. That is the depolarizing map. It appears because of how the evaluator weights outcomes, even for a code with no noise model.

The n-site moment E exp(sN) equals the squared Frobenius norm of the result of applying T at half the tilt to each site of X. Indeed, each pass gets an amplitude multiplier exp(s/2), which becomes exp(s) upon squaring. This identity holds for a general coefficient matrix, including complex off-diagonal entries.

Take p = 2/(1+t) with 0 ≤ t ≤ 1. A list of at most K singular values with squared sum one has p norm at most K^(1/p − 1/2) by Hölder’s inequality. Squaring gives K^t. The remaining factor is the squared induced p-to-2 norm of the tensor product of the half-tilt maps. The norm measures how large an output 2 norm is possible per unit input p norm.

[Fang’s Proposition B.1](https://arxiv.org/pdf/2610.00187v2#page=16) lets us multiply the one-site norms exactly. It also supplies a one-site optimizer with diagonal entries proportional to (1,x,…,x). This is the step that makes the following scalar argument valid for a bound over **all** encoders.

## How a shell enters the moment

Put m = d−1. In the diagonal subspace, use a unit vector on the zero letter and a unit vector uniform on all m other letters. The identity direction has coordinates (1,√m)/√d. In this basis Tₛ has diagonal entries A = 1 + (exp(s)−1)/d and C = 1 + m(exp(s)−1)/d. Both off-diagonal entries equal B = √m(exp(s)−1)/d.

For z = √m x the quadratic form on (1,z) is Q(z) = A + 2Bz + Cz². The radius that makes the two shell occupations equal to r on average solves

**r = (Bz + Cz²)/Q(z).**

This is also the stationary equation obtained by minimizing ln Q(z) − 2r ln z. Subtracting h(r) accounts for the normalization of the two binary shell vectors. The nonzero-letter multiplicity is already inside the normalized uniform direction. The resulting single-shell log moment per symbol is gₛ(r) in the limit.

The [envelope proof](../science/envelope.md) compares gₛ to the rate U(r). Until r = 1/d, the upper curve follows the shell. For d > 2 a tangent there goes through the perfect point (ln d, s) and lies above the intermediate shell values. The contact in the rate coordinate stays fixed as s varies. Thus the same fraction λ of active sites works at every tilt. The other sites are sent perfectly. Their combined limiting log moment per site is G(s) = λgₛ(r) + (1−λ)s.

## Two different changes of probability

**First, estimate the packet’s moment.** Divide A, Bz, Bz and Cz² by Q(z). The four resulting numbers are probabilities for the two binary indices of a matrix element. Their marginal means are both r. Repeating this draw on the active sites turns a matrix coefficient between shells into an ordinary joint count probability times an explicit normalization factor. All terms are positive, so contributions from a central range alone give a lower bound.

The code puts a coherent sine profile on W neighboring shells among b active sites. Moving W shells inward can cost order W in the mean score. Neighboring amplitudes of the normalized sine profile have total overlap cos(π/(W+1)), so the additional loss is of order b/W². Both losses have order b^(1/3) when W is of that order.

There is a second benefit to using many shells. For small s the two auxiliary counts differ on a scale √(bs), while their common fluctuations have scale √b. Summing over a width W in both indices recovers enough of the joint probability to leave a factor of order (bs³)^(−1/6) in the lower estimate, along with an exponential cost governed by sW. The [packet calculation](../science/packet.md) bounds the total log loss by a constant times 1 + Bₙ^(1/3) + ln Bₙ when Bₙ = ns³ is sufficiently large. Dividing by Bₙ makes this vanish however slowly Bₙ diverges.

**Then estimate physical success.** Take the actual probability of each value k of N, multiply it by exp(sk) and divide by the moment. This defines a new law on observable pass counts. Bounds at slightly larger and smaller tilts show concentration of this law around a chosen count fraction. Choosing the center just above the threshold and removing the weight gives a lower bound on success. The first change of probability concerned coefficients. This one concerns the evaluator’s outcomes.

## Three distances from the mean

Let f be the best asymptotic mean fraction of passes and F the required fraction. Fix 0 < R < log₂ d and d ≥ 2. The [tail proof](../science/tails.md) makes three different uses of the same moment curve.

| Threshold | Reasoning | Conclusion |
| --- | --- | --- |
| Fixed f < F < 1 | A successful outcome contributes at least exp(snF) to the moment. The tilted code gives the matching lower estimate. | The negative log probability per symbol tends to the supremum of sF − G(s) over s ≥ 0. |
| F = f + δ, with δ tending to zero and nδ^(3/2) diverging | At an interior rate, G(s) = f s + κs³ + o(s³) with κ > 0. The best small tilt is near √(δ/(3κ)). | The negative log probability is asymptotic to 2nδ^(3/2)/(3√(3κ)). |
| F = f + c n^(−2/3), with fixed c > 0 | The predicted exponent stays bounded. Direct moment comparisons replace the diverging-scale argument. | The optimal probability stays away from both zero and one. Its exact limiting behavior remains open. |

The two scales in the last row refer to the same event. Multiplying a fraction of order n^(−2/3) by n gives a count of order n^(1/3). At a threshold below nf by a diverging multiple of this count scale, the packet succeeds with probability tending to one. Above nf by a diverging multiple, even the best code succeeds with probability tending to zero.

For d = 2 and R = 0.5 the mean benchmark f is about 0.812924. Requiring F = 0.9 gives a fixed-gap exponent of about 0.114505 bits per symbol. The [finite checks](../verification/README.md) compare a direct count calculation with the asymptotic expression.

For d = 4, a rate halfway between the contact rate and two qubits gives λ = 1/2. The active sites use r = 1/4 and have mean pass fraction 3/4 in the limit. Each perfect site contributes one pass. The combined limit is (3/4 + 1)/2 = 7/8. Perfect sites contribute only the linear term in G, so the total cubic coefficient is half the active value. The [explicit formula](../science/tails.md#the-missing-quadratic-term) gives κ = 1/128.

## Where the claims come from

Watrous supplies the vectorization, singular values, norms and channel representations. The [literature comparison](../references/RELATED_WORK.md) identifies the earlier rank characterization for channel implementation, the known mean curve, the imported tensor norm theorem and related classical concentration results.

The project’s [model](../science/model.md), [envelope](../science/envelope.md), [packet](../science/packet.md) and [tails](../science/tails.md) connect those ingredients. The crucial checks are that the bound covers the whole quantum space and that the explicit encoder loses little enough to work even when a fixed-gap approximation would be too coarse. The [results page](../science/README.md) gives the precise scope.

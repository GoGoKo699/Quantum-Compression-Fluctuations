# Understanding the Bell pass threshold in 30 milestones

How often can a compressed quantum block preserve an unusually large number of its original entangled pairs? The [project overview](../README.md) poses the experiment. The [theorem and proofs](../science/README.md) give the precise claims. This map follows the reasoning between them. The [Watrous bridge](WATROUS_BRIDGE.md) connects the single educational anchor, John Watrous’s *The Theory of Quantum Information*, to the notation and physical model.

The **11 background milestones** build from a single pair to a complete block experiment. They distinguish the size of the message, the average count and the probability of passing a threshold. The **19 narrative milestones** give more space to two separate arguments. A norm bound must cover every code, while a specific encoder must approach that bound closely enough to resolve a shrinking gap. These arguments come together in the probability laws and their limits.

| Phase | Route | What the pieces explain together |
| --- | --- | --- |
| Background and preliminaries | [M01](#m01-the-untouched-reference) through M06 | How a communication constraint acts on a quantum state |
| Background and preliminaries | [M07](#m07-a-weight-for-every-pass) through M11 | How to pose the optimization with the correct units and success criterion |
| Narrative and innovation | [M12](#m12-a-rank-bound-for-every-code) through M17 | How one local operator bounds a collective code |
| Narrative and innovation | [M18](#m18-fitting-a-ball-into-the-message) through M22 | How to reach the bound while retaining coherence |
| Narrative and innovation | [M23](#m23-the-missing-quadratic-term) through M30 | How the same moment curve controls different scales of success |

## Phase I — Background and preliminaries

### M01 The untouched reference

**Central question.** How can transmission be tested when the source itself looks completely random?

**Understanding target.** Describe a maximally entangled pair of dimension d. The sender receives one half, whose state is I/d. The reference stays outside the code.

**Dependencies and role.** No earlier milestone is needed. This fixes who holds each system.

**Conceptual connection.** A decoder can reproduce I/d locally. Preserving its correlations with the reference is a stronger physical requirement.

**Sources.** [The paired source](WATROUS_BRIDGE.md#the-pair-that-tests-the-code) and [coding model](../science/model.md).

### M02 The complete Bell count

**Central question.** Which measurement outcomes make a block successful?

**Understanding target.** A pair passes on projection onto the chosen maximally entangled ray. Its whole orthogonal complement counts as failure. The n tests commute, so their sum N has integer outcomes. Success means N ≥ ⌈nF⌉.

**Dependencies and role.** M01 supplies the pairs. This step specifies what the experiment records.

**Conceptual connection.** Independent source pairs can emerge correlated after a collective code. Commutation makes the count measurable without making its law binomial.

**Sources.** [Model](../science/model.md) and [two uses of one qubit](WATROUS_BRIDGE.md#two-uses-of-one-qubit).

### M03 A matrix for a pair

**Central question.** Which component of a coefficient matrix passes a Bell test?

**Understanding target.** Write a pure vector as vec(X), stacking the two basis labels into a row and a column. Its squared length is Tr(X†X). The Bell amplitude for one pair is Tr(X)/√d.

**Dependencies and role.** M01 and M02 identify the state and the test. This gives them matrix coordinates.

**Conceptual connection.** The identity direction of a matrix carries the pass outcome. Traceless directions carry all failures.

**Sources.** [Watrous §1.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf#page=23) and [matrix conventions](WATROUS_BRIDGE.md#one-vector-two-matrix-conventions).

### M04 Counting entangled directions

**Central question.** What does a singular value decomposition tell us about entanglement?

**Understanding target.** Relate the singular values of X to Schmidt amplitudes and rank(X) to Schmidt rank. For mixtures, a bound on Schmidt number means that some pure decomposition obeys the rank bound in every term.

**Dependencies and role.** M03 gives the matrix. Rank now measures the size of its coherent support.

**Conceptual connection.** A mixture of many product vectors may have large density matrix rank and Schmidt number one. This distinction matters when a classical record is discarded.

**Sources.** [Watrous §1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf#page=31) and [model](../science/model.md).

### M05 Channels in branches

**Central question.** How does a quantum channel turn into an ensemble of vectors?

**Understanding target.** Relate a Kraus family to the normalized Choi state by applying the channel to half of a maximally entangled input. Keep the input dimension, the number of Kraus operators and the rank of one operator separate.

**Dependencies and role.** M03 and M04 connect branch matrices to bipartite vectors. The channel now enters the calculation.

**Conceptual connection.** Trace preservation fixes the reference marginal. It allows different branches to have different probabilities while their total probability stays one.

**Sources.** [Watrous §2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=21) and [normalization and order](WATROUS_BRIDGE.md#one-vector-two-matrix-conventions).

### M06 Two communication resources

**Central question.** What can go through the classical link, and what must remain coherent?

**Understanding target.** The encoder can send an unrestricted forward classical label. Its quantum register has dimension at most K in every branch, with no prior shared entanglement. At R qubits per symbol the register has at most ⌊nR⌋ qubits, so K = 2^⌊nR⌋.

**Dependencies and role.** M05 identifies the branches. This step puts the communication limit inside each one.

**Conceptual connection.** A classical label can select a decoder without increasing the dimension available to a superposition within the branch.

**Sources.** [Resource assumptions](../science/model.md) and [coding precedents](../references/RELATED_WORK.md#coding-criteria-and-resources).

### M07 A weight for every pass

**Central question.** Why study the average of exp(sN) for s positive?

**Understanding target.** A pass multiplies the weight by exp(s). On a successful block the weight is at least exp(snF). Dividing the average weight by this minimum gives an upper bound on success probability.

**Dependencies and role.** M02 supplies the count. This turns the event into an exponential moment that factors as an operator across sites.

**Conceptual connection.** Different positive s emphasize different high counts. A bound on the first moment alone cannot resolve those tails.

**Sources.** [Moment calculation](WATROUS_BRIDGE.md#why-depolarization-appears) and [tail bounds](../science/tails.md).

### M08 Rank and Schatten norms

**Central question.** How can rank enter a bound on an inner product?

**Understanding target.** For a unit Frobenius norm matrix of rank at most K, the Schatten p norm is at most K^(1/p − 1/2) for 1 ≤ p ≤ 2. Obtain this by comparing norms of its list of nonzero singular values.

**Dependencies and role.** M04 identifies that list. This prepares a numerical bound that applies in any basis.

**Conceptual connection.** Writing a moment as a squared norm will double the exponent on this rank factor.

**Sources.** [Watrous §1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf#page=32) and [norm argument](../science/envelope.md).

### M09 The cost of a shell

**Central question.** How many strings have exactly k nonzero symbols?

**Understanding target.** Choose their positions and then their values. The count is binom(n,k)(d−1)^k. With r = k/n its leading log size per site is U(r) = h(r) + r ln(d−1), where h is binary entropy in nats.

**Dependencies and role.** M06 and M08 turn a support count into the cost of a diagonal coefficient matrix.

**Conceptual connection.** A shell is a set of strings at a fixed Hamming distance from zero. Its support size charges for coherent amplitudes, even when their locations have a short classical description.

**Sources.** [Support counting](../science/packet.md) and [rate conventions](WATROUS_BRIDGE.md#one-rate-in-two-units).

### M10 The known mean benchmark

**Central question.** What pass fraction is already explained by mean distortion theory?

**Understanding target.** Invert the known mean rate–distortion curve to obtain f at the chosen rate. On the first branch solve U(r) = R ln 2 and use f = (√(1−r) + √((d−1)r))²/d. For d > 2 the mean continues linearly in rate from r = 1/d to perfect passage at R = log₂ d.

**Dependencies and role.** M02 and M09 supply the statistic and the rate coordinate. This locates the point above which success becomes rare.

**Conceptual connection.** Mean distortion is one minus the mean pass fraction. The full pass distribution is additional information.

**Sources.** [Fang’s mean result and the isotropic curve](../references/RELATED_WORK.md#the-main-imported-theorem) and [benchmark](../science/README.md).

### M11 The full operational question

**Central question.** Which optimization would decide how often an unusually good block can occur?

**Understanding target.** Fix d, n and R. Maximize the probability of at least ⌈nF⌉ passes over all legal codes. Distinguish the threshold F from the mean benchmark f, including when F approaches f as n grows.

**Dependencies and role.** M01–M10 combine the experiment, matrix representation, budget, mean and probability criterion. This completes the background phase.

**Conceptual connection.** The two obligations are to rule out better collective codes and to exhibit a physical code with enough probability in the specified tail.

**Sources.** [Problem and claims](../science/README.md) and [allowed operations](../science/model.md).

## Phase II — Narrative and innovation

### M12 A rank bound for every code

**Central question.** Why does unlimited classical communication leave a useful constraint on a collective output?

**Understanding target.** Refine each classical branch into Kraus operators. Each composite matrix factors through the quantum register, so its rank is at most K. The normalized Choi state therefore has Schmidt number at most K.

**Dependencies and role.** M04–M06 and M11 convert the communication problem into the admissible matrices for the converse.

**Conceptual connection.** The expectation of a fixed observable is linear in the output state. A bound for each vector survives mixing. Conversely, averaging conjugate local shifts and phases makes the reference maximally mixed while preserving every count probability.

**Sources.** [Code reduction](../science/model.md) and [one-shot implementation results](../references/RELATED_WORK.md#coding-criteria-and-resources).

### M13 A code for chosen amplitudes

**Central question.** How can the sender use a small coherent support while accepting every input string x?

**Understanding target.** Prepare a superposition of supported strings y, form the difference x−y modulo d in each coordinate, and send that difference classically. Send the support index of y coherently. Adding the difference reconstructs the output label.

**Dependencies and role.** M06, M09 and M12 motivate the reverse direction. This supplies a real encoder for later lower bounds.

**Conceptual connection.** Each branch is a common shift of the matched reference and output labels. This leaves the full count law unchanged while respecting the required reference marginal on average.

**Sources.** [Shift construction](../science/model.md) and [worked code](WATROUS_BRIDGE.md#two-uses-of-one-qubit).

### M14 From one test to depolarization

**Central question.** Which linear map represents a positive weight on the Bell outcome?

**Understanding target.** The single-pair exponential operator acts on X as X + (exp(s)−1)Tr(X)I/d. Dividing by exp(s) leaves a depolarizing map with traceless multiplier exp(−s).

**Dependencies and role.** M03, M07 and M12 bring every collective code into a tensor power of the same map.

**Conceptual connection.** The map represents the measurement weight. It does not assume that the actual encoder or decoder adds depolarizing noise.

**Sources.** [Moment operator](../science/envelope.md) and [vectorization calculation](WATROUS_BRIDGE.md#why-depolarization-appears).

### M15 The collective norm bound

**Central question.** What prevents a general matrix entangled across sites from improving the moment bound?

**Understanding target.** Use p = 2/(1+t), 0 ≤ t ≤ 1. Writing the moment as a squared norm at half the tilt and using M08 gives a factor K^t times a squared induced p-to-2 norm. Fang’s multiplicativity theorem factors that norm over n uses.

**Dependencies and role.** M08, M12 and M14 isolate the imported theorem that makes the converse global.

**Conceptual connection.** A product norm value bounds nonproduct matrices too. The scalar optimization that follows is justified by this theorem, without imposing symmetry on the code.

**Sources.** [Fang, Proposition B.1](https://arxiv.org/pdf/2610.00187v2#page=16) and [application](../science/envelope.md).

### M16 A scalar moment at a given rate

**Central question.** How do d diagonal entries reduce to two coordinates and one variable z?

**Understanding target.** Group the equal small entries into their normalized uniform direction. In the zero and uniform nonzero basis the local quadratic form is A + 2Bz + Cz². The expression for g_s(r) minimizes its logarithm minus 2r ln z and then subtracts h(r).

**Dependencies and role.** M09 and M15 connect a one-site norm calculation to a population fraction r.

**Conceptual connection.** The stationary z fixes the expected fraction of nonzero sites. The same positive z will later make two prescribed shell counts likely enough to estimate.

**Sources.** [Scalar optimization](../science/envelope.md) and [two-coordinate calculation](WATROUS_BRIDGE.md#how-a-shell-enters-the-moment).

### M17 Why the straight segment starts at the same rate

**Central question.** Why does the switch between curved and straight branches stay at U(1/d) for every positive s?

**Understanding target.** Follow the supporting lines to g_s as a function of U. Up to r = 1/d the slope decreases with rate. For d > 2 the tangent there also meets the perfect point (ln d, s) and dominates the intervening single-shell values.

**Dependencies and role.** M10 and M16 turn the scalar bound into a single curve for each s.

**Conceptual connection.** The shared contact allows the same division of the block to work for many tilts. For d = 2 the two contact rates coincide.

**Sources.** [Contact and curvature proof](../science/envelope.md) and [split-block checks](../verification/README.md).

### M18 Fitting a ball into the message

**Central question.** Does charging U(r) for a shell leave room for more than one weight?

**Understanding target.** Count all strings with at most ⌊nr⌋ nonzero entries. A product distribution with total nonzero probability r bounds their number by exp(nU(r)) for r ≤ (d−1)/d. Below the uniform weight the sharper factor of order 1/√n absorbs integer rounding.

**Dependencies and role.** M09, M13 and M17 identify a low-cost region of the diagonal space from which to choose a code.

**Conceptual connection.** A hard dimension bound counts the union of supports. It allows coherent superpositions over many shells inside the same ball.

**Sources.** [Packet support](../science/packet.md) and [hard message budget](../science/model.md).

### M19 A coherent packet near the boundary

**Central question.** Why spread the amplitude over about n^(1/3) adjacent shells?

**Understanding target.** Use uniform amplitudes within each shell and a normalized sine profile across the last w shells. Moving inward costs order w in the count. A smooth profile limits the loss from incomplete overlap between neighbors to order n/w². Balancing these costs gives w of order n^(1/3).

**Dependencies and role.** M13 and M18 turn the available support into one state with phase coherence between neighboring weights.

**Conceptual connection.** Measuring the shell label would erase the cross terms that give the packet its large mean. The classical record in M13 contains only the displacement.

**Sources.** [Sine profile](../science/packet.md) and [count scale](../science/tails.md).

### M20 A probability law for two shell indices

**Central question.** How can an exponential moment involving many amplitudes be estimated without cancellations?

**Understanding target.** For s > 0 the four entries A, Bz, Bz, Cz² are positive. Dividing by their sum defines a joint law on two binary coordinates. The stationary z makes both mean occupations r.

**Dependencies and role.** M16 and M19 identify the left and right shell indices in the quadratic form. Their coefficient sum becomes a probability calculation.

**Conceptual connection.** The auxiliary coordinates refer to the two sides of a matrix element. The measured pass count has a different law, which will receive its own exponential tilt.

**Sources.** [Positive coefficient estimate](../science/packet.md) and [the two tilts](WATROUS_BRIDGE.md#two-different-changes-of-probability).

### M21 A loss small enough for a moving threshold

**Central question.** Why can a polynomial factor in n spoil a correct fixed-threshold argument?

**Understanding target.** Put Bₙ = ns³. In the regime of small s and diverging Bₙ, the central portion of each packet has width w of order n^(1/3). Summing over both indices compensates for narrow individual shell probabilities. Recognize why the remaining logarithmic loss is o(Bₙ), even for Bₙ growing more slowly than ln n.

**Dependencies and role.** M19 and M20 supply the amplitudes and the auxiliary law. This establishes the accuracy needed close to the mean.

**Conceptual connection.** Conditioning on the number of coordinate disagreements separates fluctuations of the common weight from the smaller fluctuations of the weight difference.

**Sources.** [Uniform packet estimate](../science/packet.md) and [shrinking gaps](../science/tails.md).

### M22 Reaching the straight segment

**Central question.** How does a code attain the line between the contact point and perfect transmission?

**Understanding target.** For L = R ln 2, d > 2 and U(1/d) < L < ln d, devote a fraction λ = (ln d − L)/(ln d − U(1/d)) of the block to the contact packet. Send the rest perfectly. Multiply message dimensions and add log moments.

**Dependencies and role.** M17 and M21 combine the converse geometry with a physical construction over the entire rate range.

**Conceptual connection.** The split is a division of sites within each block. A random decision to send an entire block perfectly could violate the hard budget.

**Sources.** [Split construction](../science/packet.md) and [mixed-rate comparison](../verification/README.md).

### M23 The missing quadratic term

**Central question.** What feature of the best asymptotic log moment determines the scale of fluctuations?

**Understanding target.** At a fixed interior rate, the optimized per-site log moment near zero is f s + κs³ + o(s³), with κ > 0. Follow the cancellation of the quadratic term after optimizing z. On the split branch only the packet contributes a cubic term.

**Dependencies and role.** M10, M16 and M22 tie the known mean to the next nonzero term and identify the source of the unusual scale.

**Conceptual connection.** This expansion concerns an asymptotic moment bound. A finite code can have positive variance. Differentiating its log moment twice and sending n to infinity would require separate justification.

**Sources.** [Cubic expansion](../science/tails.md) and [its meaning](WATROUS_BRIDGE.md#three-distances-from-the-mean).

### M24 A fixed excess over the mean

**Central question.** How can an upper bound on success become the exact exponential rate?

**Understanding target.** For f < F < 1, maximize sF minus the limiting per-site log moment over positive s. For the reverse inequality, tilt the packet’s count distribution to concentrate just above F, then undo that tilt.

**Dependencies and role.** M07, M15, M21 and M22 give a common log moment on both sides. This establishes the first tail law.

**Conceptual connection.** Matching moments at nearby tilts controls an interval of counts. A single large moment could otherwise come from a very different threshold.

**Sources.** [Fixed-threshold argument](../science/tails.md) and [result statement](../science/README.md).

### M25 A shrinking excess

**Central question.** How quickly does success decay when F = f + δ and δ tends to zero?

**Understanding target.** Maximizing sδ − κs³ selects s near √(δ/(3κ)). If nδ^(3/2) diverges, the negative log of optimal success divided by nδ^(3/2) tends to 2/(3√(3κ)).

**Dependencies and role.** M21, M23 and M24 connect the uniform loss estimate to a tilt that tends to zero.

**Conceptual connection.** The optimization predicts the constant. Uniform control of the attainable moment at this scale is what proves it for every allowed sequence of gaps.

**Sources.** [Moderate deviations](../science/tails.md) and [packet estimate](../science/packet.md).

### M26 The critical window

**Central question.** What remains true once the predicted exponent is only of constant size?

**Understanding target.** At F = f + c n^(−2/3) with fixed c > 0, the excess in the count is c n^(1/3). A moment bound keeps the optimal probability below one. A packet estimate and a second moment comparison keep it above zero. When the threshold lies below or above nf by a diverging multiple of n^(1/3) passes, success tends to one or zero, respectively.

**Dependencies and role.** M19, M21 and M25 identify where logarithmic asymptotics alone lose resolution.

**Conceptual connection.** Two strict bounds do not identify a limiting distribution. Convergence and the exact critical probability remain separate questions.

**Sources.** [Window bounds](../science/tails.md) and [scope of the results](../science/README.md).

### M27 The endpoints as controls

**Central question.** What changes when the message is trivial or the evaluator requires every pair to pass?

**Understanding target.** At K = 1 the diagonal product construction gives independent passes with probability 1/d, and the limiting log moment has a quadratic term. At F = 1 the best probability is K/d^n for K ≤ d^n, by the overlap of a rank-K vector with a maximally entangled vector.

**Dependencies and role.** M04, M12 and M23 identify exactly where the interior cubic law stops applying.

**Conceptual connection.** A single extremal overlap can settle the all-pass event. It cannot decide the probability of passing any specified smaller number of sites.

**Sources.** [Boundary cases](../science/README.md), [rank reduction](../science/model.md) and [finite controls](../verification/README.md).

### M28 Qubits and larger alphabets

**Central question.** Which numerical examples distinguish the possible shapes of the answer?

**Understanding target.** At d = 2 and R = 0.5 the benchmark is about 0.812924. For F = 0.9 the exponent in bits is about 0.114505. In d = 3 and 4 compare the split code’s log moment with one shell at the same rate.

**Dependencies and role.** M17, M22 and M24 give independent quantitative predictions for the two branches.

**Conceptual connection.** Finite recurrences and low-rank matrix tests can reveal a normalization error or a missing branch. The asymptotic converse still depends on a proof.

**Sources.** [Reproduction instructions](../verification/README.md) and [numerical record](../verification/expected.json).

### M29 What earlier problems already explain

**Central question.** How much of the tail law follows from previous results on distortion, Fourier concentration or state preparation?

**Understanding target.** Identify the imported mean curve and multiplicative norm, the binary diagonal concentration results and the restrictions in related Bell-mixture problems. Distinguish preparing a prescribed tensor power from optimizing the count over all outputs.

**Dependencies and role.** M11, M15, M24–M26 and M28 position the claims against results with nearby assumptions.

**Conceptual connection.** A classical construction can supply a quantum code, but a bound restricted to diagonal matrices would leave collective quantum inputs untreated. A fixed-gap estimate can also leave a shrinking gap unresolved.

**Sources.** [Comparison with primary literature](../references/RELATED_WORK.md) and [proof dependencies](WATROUS_BRIDGE.md#where-the-claims-come-from).

### M30 The complete compression result

**Central question.** Why do a universal norm inequality and one explicit family of codes give the same scales?

**Understanding target.** Trace the hard message bound through the Schmidt rank, the depolarizing moment and the supporting line. Trace the encoder through the shell packet, the positive coefficient estimate and the split block. Explain where these paths meet for a fixed excess, a shrinking excess and a critical excess.

**Dependencies and role.** M11, M12–M17, M18–M22 and M23–M29 bring the physical problem, the two proof directions and the evidence together.

**Conceptual connection.** Allowing collective operations leaves the optimized exponential laws unchanged from those reached by the constructed codes. The remaining critical-window bounds leave room for differences in finite probabilities.

**Sources.** [Overview](../README.md), [theorem and proof guide](../science/README.md), [scope comparison](../references/RELATED_WORK.md) and [independent checks](../verification/README.md).

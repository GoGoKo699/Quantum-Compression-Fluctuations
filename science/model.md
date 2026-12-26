# A quantum message with a free classical record

[Results](README.md) · [Moment bound](envelope.md)

Alice receives one half of each of $`n`$ maximally entangled pairs of local dimension $`d`$. The other halves remain with an inaccessible reference. This purifies the memoryless source with density matrix $`I/d`$. Alice sends a quantum register of dimension at most $`K`$ and an arbitrary forward classical message. Bob produces $`n`$ systems. They can use local ancillas, randomness and collective operations. They start without shared entanglement. Every run counts, including any declared failure.

| Resource | Convention |
| --- | --- |
| Quantum message | $`K=2^{\lfloor nR\rfloor}`$ at rate $`R`$ qubits per source symbol |
| Classical message | Unlimited, sent from Alice to Bob |
| Score | Count $`N`$ of passing reference–output pairs |

The evaluator measures each corresponding pair with the two projections $`\Phi`$ and $`I-\Phi`$, where

```math
|\phi\rangle=d^{-1/2}\sum_{j=0}^{d-1}|jj\rangle,
\qquad \Phi=|\phi\rangle\langle\phi|.
```

All failure modes contribute equally. The score operator is the sum of the commuting single-pair projectors. Its spectral distribution gives the law of $`N`$. This is a fidelity test on the output and the reference. The encoder and decoder never access the reference. The probability of at least $`\lceil nF\rceil`$ passes is the complement of the probability that the observed distortion exceeds $`1-F`$.

## The exact finite-dimensional reduction

For any real function of the count, the largest expected value over codes equals the largest expected value on a **pure state of Schmidt rank at most K** across reference and output. The same claim holds for the complete count law if mixtures of such states are allowed.

**Upper bound.** Refine the classical instrument into individual Kraus operators and likewise refine the decoder for analysis. Each resulting matrix factors through the quantum message. Its rank is at most $`K`$. Applied to the source purification, it contributes a vector with that Schmidt rank. The final count distribution is their probability mixture.

**Reverse direction.** A test vector need not have the correct reference marginal. Average each pair under independent conjugate Weyl shifts $`\bar U\otimes U`$ with $`U`$ chosen uniformly among the cyclic shifts and phases and their products. Every count projector is invariant. The reference is now maximally mixed, so this is a normalized Choi state. The ensemble consists of vectors of rank at most $`K`$, even though the mixed state can have much higher ordinary rank.

To implement it, absorb each weight into its vector. Write the resulting vectors as $`(I\otimes B_j)|\phi\rangle^{\otimes n}`$. The reference marginal gives $`\sum_j B_j^\dagger B_j=I`$. Write $`B_j=V_j A_j`$, where the image of $`A_j`$ fits into the message register and $`V_j`$ maps this image isometrically into the output. Alice applies the instrument with matrices $`A_j`$ and sends its outcome and the quantum register. Bob applies the indicated isometry, extended on any unused dimensions. This uses the [rank characterization of a channel](../references/RELATED_WORK.md) and adds a count-preserving marginal repair.

## A direct shift encoder

The lower bound needs only a diagonal vector $`\sum_y w_y|y,y\rangle`$ with real amplitudes, unit norm and at most $`K`$ nonzero entries. Let $`i(y)`$ be a distinct register label for each such string. Subtraction and addition below act coordinatewise modulo $`d`$.

1. Prepare the amplitude state $`\sum_y w_y|i(y)\rangle`$ locally. Coherently compute the string from its label, subtract it from the input and uncompute the temporary string.
2. Measure the displaced input in the computational basis. Send the result $`a`$ classically, using at most $`\lceil n\log_2 d\rceil`$ bits, and send the unmeasured label register.
3. Bob maps $`|i(y)\rangle`$ to $`|a+y\rangle`$ isometrically. The injective decoder can erase the old label reversibly.

For each input basis string $`x`$, the Kraus operator for the record $`a`$ multiplies $`|x\rangle`$ by $`w_{x-a}`$. Their squared magnitudes sum to one. On the source purification every record has probability $`d^{-n}`$. The conditional output is the desired vector shifted on both halves, so **each record has the same count law**.

For the [packet](packet.md), order the labels first by shell, then by support positions, then by the nonzero digits. Counts of completions of each prefix follow from binomial coefficients and powers of $`d-1`$. Successive controlled rotations with branch probabilities given by the remaining squared weights prepare the state. A shell index followed by a uniform admissible rank gives an equivalent implementation. Prefix counting, modular arithmetic and unranking can use reversible arithmetic with local scratch reset by uncomputation. Local gates and precision are unrestricted in this communication model. No data oracle is supplied. An additive approximation to a state requires special care for exponentially rare events, so all claims use exact operations.

## Matrix convention

Write a vector as $`\sum_{ij}X_{ij}|i\rangle|j\rangle`$. Its normalization is $`\mathrm{Tr}(X^\dagger X)=1`$, and its Schmidt rank is the rank of $`X`$. On a single site the pass projection acts on matrices as $`P(X)=\mathrm{Tr}(X)I/d`$. This identity follows by contracting the two equal indices of the Bell vector. On the diagonal subspace it is the all-ones matrix divided by $`d`$. The [upper bound](envelope.md) keeps the full matrix space.

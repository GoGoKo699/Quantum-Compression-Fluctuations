# Quantum compression fluctuations

**How often can a compressed block beat its average fidelity benchmark?** At half a transmitted qubit per source qubit, the best asymptotic average is **81.29%** of Bell checks passed. Requiring **90%** makes success exponentially rare. Even the best collective encoder has success probability $`2^{-nI+o(n)}`$ with $`I\approx0.1145045`$ bits per symbol.

[Theorem and proofs](science/README.md) · [Learning map](learning/MILESTONES.md) · [Prior work](references/RELATED_WORK.md) · [Reproduce the checks](verification/README.md)

## The experiment

Alice compresses independent maximally mixed quantum systems. She can send Bob unlimited classical information, with a hard limit on the quantum message and no preshared entanglement. An evaluator kept a reference for each input and checks each reconstructed pair against its original maximally entangled state. Every run counts. A whole block passes if enough pairs pass.

At any fixed interior rate, the transition in the **number of passes** occurs on the **cube-root scale**. Write $`f`$ for the known optimal mean fraction, and let the block have $`n`$ symbols of any fixed dimension.

| Required count | Best probability of passing the block |
| --- | --- |
| Below $`nf`$ by much more than $`n^{1/3}`$ | Tends to one |
| $`nf+c n^{1/3}`$ for any fixed positive $`c`$ | Stays bounded away from zero and one |
| Above $`nf`$ by much more than $`n^{1/3}`$ | Tends to zero |

For a shrinking excess fraction $`\delta`$ with $`n^{2/3}\delta\to\infty`$, the negative log probability grows as a [specific constant](science/tails.md) times $`n\delta^{3/2}`$. We give the full exponent for fixed excess as well. The exact optimal probability at a fixed offset inside the transition remains open.

## How the code works

Alice prepares a superposition of strings with nearby numbers of nonzero symbols. She subtracts this string from the input, sends the measured difference classically and sends a compact label for the string as a quantum register. Bob reverses the subtraction. Measuring the weight too would destroy the coherence that raises the pass count.

The [construction](science/packet.md) fits every branch into the same message size. For dimensions above two and sufficiently high rates, it transmits some symbols perfectly and uses the same compression rule on the rest. The [converse](science/envelope.md) allows arbitrary joint encoding and decoding. The result concerns communication cost, with local operations unrestricted.

## Read and reproduce

Start with the [reference and message model](science/model.md) or use the [Watrous reading bridge](learning/WATROUS_BRIDGE.md). The [reading guide](llms.txt) maps individual questions to the proofs.

From the repository root run the following command with Python 3.9 or later.

```bash
python3 verification/run_all.py
```

The standard-library checks compare exact small codes, non-diagonal matrices, a binary exponent and the change of strategy in higher dimensions with [recorded outputs](verification/expected.json). The asymptotic statements depend on the proofs and the [cited norm theorem](references/RELATED_WORK.md).

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

# Reproducing the numerical checks

Run `python3 verification/run_all.py` from the repository root with Python 3.9 or later. The script uses only the standard library and writes JSON to standard output. It exits with an error if an internal check fails or a result differs from `expected.json`. Fractions and integers must agree exactly. Floating point comparisons allow an absolute error of 2e-10.

- **Encoder.** For each classical difference, the script decodes the coherent support index and applies the local Bell projectors to the full bipartite state. It compares the exact pass probabilities, ordered from zero passes to all passes, with an independent polynomial expansion.
- **Moment bound.** A fixed seed generates 36 complex low-rank matrices in dimensions 2, 3 and 4. The script tests each at three tilts. It also checks the product and perfect transmission laws.
- **Qubits.** At half a qubit per symbol and 90 percent passes, the closed exponent is compared with numerical optimization of the moment bound. An integer recurrence evaluates the finite sphere probabilities before taking logarithms.
- **Mixed rates.** In dimensions 3 and 4, two equal blocks combine a sphere at the transition rate with perfect transmission. Each reported length is for one block. At the largest length the resulting moment exceeds the limiting single-sphere moment at the same budget. The script also checks both points of contact of the supporting line and samples the power quotient on a grid.

The moment results use natural logarithms per symbol. The qubit exponents use bits per symbol. These finite tests can reveal discrepancies but cannot establish the asymptotic claims.

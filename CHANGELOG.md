# Release history

## [9.1] - 2026-12-22

### Fixed

- A real integral no longer shows a complex "exact" value. The integral of ln(x)/(1 + x) from 0 to 1 is now −π²/12; it was shown with an imaginary part.

## [9.0] - 2026-12-21

### Added

- Inspect the domain, singularities, symmetry and periodicity. Show Steps explains each rule and offers alternative derivations when available.
- Use SymPy or Rubi rules from More options and compare the two engines. Failed checks keep the candidate out of the answer.
- Compare numerical methods against a shared reference. Preview the step size and see fixed-rule panels on the graph for up to 60 subintervals.
- The web edition runs locally in a browser worker and supports offline use.

## [8.3] - 2026-12-15

### Added

- Show Steps explains the integration rule before evaluating the result. It can show repeated integration by parts, substitutions, partial fractions, powers and quadratic radicals, piecewise integration and one-sided limits. For example, the integral of eˣ sin(x) shows both applications of integration by parts and how to solve for the original integral.

### Fixed

- Nested real odd roots keep exact answers across sign changes, including reversed and decimal bounds. For example, the integral of ∛(∛x − 1) from −1 to 1 is −99·∛2/70.
- Graphs display real roots in their familiar notation while evaluating the real branch.

## [8.2] - 2026-12-15

### Added

- Auto can derive exact answers by substitution and show the change of variable and bounds. The integral of ∛(∛x − 1) from 0 to 1 gives −81/140.
- When Auto obtains only a numerical value, it can identify simple forms using two independent high-precision calculations. The result and steps label these values as numerically recognised. If identification times out, the numerical answer is retained.

### Fixed

- Nested real powers preserve signs and check the domain of even roots before simplifying. On [−8, 0], the integral of √(x^(2/3)) is 12 and the integral of (x^(2/3))^(3/2) is 32.

## [8.1] - 2026-12-14

- [Open Integral Calculator Web](https://lpts1011.github.io/Integral-Calculator-Web/). Definite integrals, limits and parameters now use real odd roots for negative numbers.
- The integral of ∛(∛x − 1) from 0 to 1 now gives approximately −0.5785714286 and displays its graph. The integral of ∛x from −1 to 0 gives −3/4.
- Graphs and numerical methods now handle odd roots of functions that change sign between sample points. Even roots retain their usual domain restrictions.

## [8.0] - 2026-12-14

- [Open Integral Calculator Web](https://lpts1011.github.io/Integral-Calculator-Web/) on a computer or phone. Calculations, graphs and steps run on your device. After the first download, you can work offline.
- Insert fractions, powers, roots, functions, π and ∞ using the toolbar. Press Enter or choose Calculate to start.
- Improved handling of divergent integrals, very large or small exact results, and narrow Gaussian peaks.
- The web project now maintains its own engine, tests, offline cache and release history. It starts from [Integral Calculator v8.0](https://github.com/lpts1011/Integral-Calculator/releases/tag/v8.0).

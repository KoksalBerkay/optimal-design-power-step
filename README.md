# The sharp power step for inverse-trace optimal design

Author: [Köksal Berkay Denktaş](https://orcid.org/0009-0008-9261-1007)

Preprint DOI: [10.5281/zenodo.25410226](https://doi.org/10.5281/zenodo.25410226)

For real $q>1$, the usual sensitivity-power update for inverse-trace loss $\operatorname{tr}(M^{-q})$ is monotone on every finite design space in the stated model exactly when $0<\lambda\le1/q$. This proves the monotonicity conjecture recorded by [Yu, Section 5](https://doi.org/10.1214/09-AOS761) and gives the largest universally monotone step. For larger steps, the one-iteration loss ratio is unbounded even with two rank-one points. Throughout the safe range, positive starting weights give convergence of the information matrices to the unique optimum.

## Manuscript and verification

- [PDF](paper/Denktas%20-%20The%20sharp%20power%20step%20for%20inverse-trace%20optimal%20design.pdf) and [LaTeX source](paper/paper.tex).
- `OptimalDesign.lean` verifies the exact update ratios and losses for the worked example, and an integer two-term gap identity. `AXIOMS.txt` records the audit.
- `check_exact.py` independently reproduces the example and tests the two matrix bounds on 960 exact rational cases for $q=2,3,4$. The manuscript proves the real-power bound and convergence.

Run `./check.sh` with Lean 4.36.0 and Python 3. Set `LEAN` to use a standalone Lean binary. Run `./check.sh --pdf` with Tectonic or pdfLaTeX to rebuild the manuscript.

## License

[CC BY 4.0](LICENSE).

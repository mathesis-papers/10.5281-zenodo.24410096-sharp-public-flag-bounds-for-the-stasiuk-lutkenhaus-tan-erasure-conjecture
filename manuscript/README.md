# Sharp public-flag bounds for the Stasiuk–Lütkenhaus–Tan erasure conjecture

The note answers the operational conjecture immediately after Theorem 2,
Section III A, page 5 of Stasiuk–Lütkenhaus–Tan, arXiv:2212.06975v3.
A rational four-state witness retains the entire public flag and obstructs
every joint CPTP erasure channel. Its total correct-state disturbance plus
remaining error-state distance is at least `38004/50005`.
Under exact preservation, the minimum residual distance is
`399760004/500100005`, attained by the stated random-unitary channel.
For the full real qubit family it is `sqrt(1-s^2) * abs(cos(2 theta))`.
The note also gives a short proof of the unflagged nondisturbance consequence
of Koashi–Imoto (2002), with exact residual distance `sqrt(1-s^2)`.

## Files and mathematical coverage

- `note.tex` and `note.pdf`: statement, complete proofs, source locators and references.
- `metadata.json`: author, license and problem identification.
- `verify.py` and `verification.json`: exact finite rational matrix calculations.

The pinned Lean file linked in the note contains `result : ¬ claim` for the
universal erasure assertion, together with the rational disturbance bound.
The parameter family, three-qubit preparation, Chernoff-preserving measurement,
Bell calculation, sharp residual minimum, attaining channel, unflagged
nondisturbance and orthogonal-record channel are written proofs in the note.
The Python calculation checks the finite witness, not arbitrary channels.

## Build

Use Tectonic 0.17.0:

```sh
tectonic note.tex
```

Alternatively, with an ordinary LaTeX installation:

```sh
pdflatex -interaction=nonstopmode -halt-on-error note.tex
pdflatex -interaction=nonstopmode -halt-on-error note.tex
```

All bibliography entries are included directly in `note.tex`; no BibTeX run,
external figures or custom style files are required.

## Exact finite calculation

Python 3.9 or later and its standard library suffice:

```sh
python3 verify.py > verification.json
```

The script uses rational numbers throughout. Positive density operators are
certified as half-sums of two orthogonal rank-one projectors. Squared matrix
differences give the trace distances, and rational expectations certify the
strict Bell inequality. The arbitrary-channel inequality follows from the
triangle inequality and trace-distance contraction in Proposition 1.
Exact matrix identities also establish the two fixed correct states and
the residual distance of the attaining random-unitary channel.

## Authors and license

Haobo Ma — ChronoAI Pte Ltd, Singapore.

Wenlin Zhang — National University of Singapore; ChronoAI Pte Ltd, Singapore.

Creative Commons Attribution 4.0 International (CC BY 4.0), `cc-by-4.0`.

# Three dimensions suffice for a binary one-dependent process with no finite block representation

**Zhouding Liu** · Independent researcher · 27 December 2026

[Paper](Three_Dimensions.pdf) · [LaTeX source](Three_Dimensions.tex) · [Exact checks](check_dimensions.py)

AI-assisted research preprint. It has not undergone independent peer review.

## The question

[De Valk, Question 22 on page 22 (1994)](https://ir.cwi.nl/pub/13206/13206D.pdf) asks whether a one-dependent process admitting an m-dimensional Hilbert space representation must be an m-block factor of iid variables. The [1993 Annals paper](https://doi.org/10.1214/aop/1176989130) gives the background. In the four-symbol construction reproduced in Theorem 4.1 of the tract, square gaps encode a sequence with no finite linear recurrence. This prevents that particular construction from settling the finite-dimensional question.

## Result

For every minimal dimension m ≥ 3 the paper constructs a stationary one-dependent fair binary process that cannot be an iid block factor of **any** finite length. Every finite word has positive rational probability. One-step conditional probabilities can be arbitrarily close to one half uniformly over finite past words.

In dimension three the two maps are the matrix congruences used in the [two-correlation paper](https://github.com/ffxrqyzby954-create/Gandolfi-Keane-de-Valk-Two-Correlations), with parameters chosen to produce an irrational rotation. Run probabilities divided by their geometric rate keep oscillating along every sequence of multiples of any fixed integer. A positive compact operator excludes this behavior for finite windows of iid inputs and also for observations of stationary Markov chains with a bounded lagged joint density.

## Verification

With TeX Live, Python 3 and SymPy run

~~~sh
pdflatex -halt-on-error Three_Dimensions.tex
pdflatex -halt-on-error Three_Dimensions.tex
python3 check_dimensions.py
~~~

The program compares 257 run probabilities to integer matrix products, checks 16,382 nonempty words and tests 66 exact Hankel determinants. The irrationality argument and the periodicity test are analytic.

**MSC 2020** 60G10, 60G07, 47B65, 60J05, 15B48

**Keywords** de Valk, finite dependence, one-dependent binary process, block factor, Hilbert space representation, positive operator, peripheral spectrum, hidden Markov chain.

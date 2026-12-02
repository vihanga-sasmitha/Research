# Hypotheses

**Research question:** What is the effect of contact-aware motion correction
on foot sliding and ground penetration when transferring animation between
humanoid characters with different proportions?

## H1: Foot sliding
Contact-aware correction reduces mean foot-sliding distance during ground
contact compared with baseline retargeting.

- Metric: horizontal distance the ankle moves during each contact interval,
  divided by leg length.
- Test: paired Wilcoxon signed-rank test, baseline vs corrected.

## H2: Ground penetration
Contact-aware correction reduces mean and maximum ground-penetration depth
compared with baseline retargeting.

- Metric: depth of the ankle and toe below their rest height, divided by
  leg length. Also the percentage of frames that penetrate.
- Test: paired Wilcoxon signed-rank test, baseline vs corrected.

## H3: Motion fidelity
Contact-aware correction does not significantly distort the original motion.

- Metric: joint-angle difference between corrected and baseline leg bones,
  and maximum jerk (smoothness).
- Pass condition: agree with your supervisor on a number, for example
  a mean difference under 5 degrees.

## Scope
Humanoid characters, walking motions, flat ground.
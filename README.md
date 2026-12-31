# Circular lenses from diffraction data

The proposed problem asks whether a single calibrated, off-axis complex spectrum determines a lens in a three-image regime with overlapping delay contributions.

[proof.md](proof.md) proves the support restriction, injectivity in the complementary regime and uniqueness with additional aligned data. [example.md](example.md) proves an exact aligned degeneracy within the proposed class and shows why that pair fails for the off-axis problem. Neither settles the proposed injectivity question. The results concern an ideal thin lens with a known exterior, exact phase calibration and unrestricted frequencies. No finite-band stability estimate is asserted.

Run from this directory with Python 3.9 or newer.

    python3 -B check.py

The expected output is [output.txt](output.txt). The standard-library script uses exact rational polynomial integration. It checks the example's mass and image brackets, overlap and perturbation bounds, the first four aligned raw moments starting with degree zero, and the off-axis third moment in two ways. The latter compare a direct substitution including the Jacobian with the sign-definite integral obtained by parts. Five negative controls perturb mass, offset, Jacobian, residual sign and angular coefficient. These finite checks do not certify the general uniqueness arguments or equality of all moments.

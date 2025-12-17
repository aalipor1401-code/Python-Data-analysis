import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
import warnings

# Suppress runtime warnings from division by zero in log
warnings.filterwarnings("ignore", category=RuntimeWarning)

# --- Parameters ---
# Class w1 (Healthy)
mu1, sigma1 = 50, 10
# Class w2 (Diseased)
mu2, sigma2 = 70, 8

# --- Part 1: Equal Priors, Equal Losses ---
p_w1_part1 = 0.5
p_w2_part1 = 0.5
# Threshold eta = P(w1)/P(w2)
eta1 = p_w1_part1 / p_w2_part1

# Create a range of x values
x = np.linspace(0, 100, 1000)

# Calculate Probability Density Functions (PDFs)
pdf1 = norm.pdf(x, mu1, sigma1)
pdf2 = norm.pdf(x, mu2, sigma2)

# Calculate Likelihood Ratio
epsilon = 1e-9
likelihood_ratio = pdf2 / (pdf1 + epsilon)

# Find the decision boundary for Part 1
idx1 = np.argmin(np.abs(pdf1 - pdf2))
decision_boundary1 = x[idx1]

# --- Plotting for Part 1 ---

# Plot 1.1: PDFs and Decision Boundary
plt.figure(figsize=(12, 6))
plt.plot(x, pdf1, label=f'$p(x|w_1)$: Healthy ~ N({mu1}, {sigma1**2})')
plt.plot(x, pdf2, label=f'$p(x|w_2)$: Diseased ~ N({mu2}, {sigma2**2})')
plt.axvline(decision_boundary1, color='r', linestyle='--', label=f'Decision Boundary 1: x = {decision_boundary1:.2f}')
plt.title('Part 1: PDFs for Healthy and Diseased Patients')
plt.xlabel('Biomarker value (x)')
plt.ylabel('Probability Density')
plt.legend()
plt.grid(True)
plt.savefig('plot1_PDFs_and_Boundary.png')  # <-- ذخیره نمودار اول
plt.show()

print(f"Part 1 - Decision Boundary: x = {decision_boundary1:.2f}")

# Plot 1.2: Likelihood Ratio and Decision Regions
plt.figure(figsize=(12, 6))
plt.plot(x, likelihood_ratio, label='$\Lambda(x) = p(x|w_2)/p(x|w_1)$')
plt.axhline(eta1, color='g', linestyle='--', label=f'Threshold $\eta = {eta1:.2f}$')
plt.fill_between(x, 0, eta1, where=likelihood_ratio < eta1, color='blue', alpha=0.3, label='Decide $w_1$ (Healthy)')
plt.fill_between(x, eta1, np.max(likelihood_ratio), where=likelihood_ratio > eta1, color='red', alpha=0.3, label='Decide $w_2$ (Diseased)')
plt.title('Part 1: Likelihood Ratio and Decision Regions')
plt.xlabel('Biomarker value (x)')
plt.ylabel('Likelihood Ratio $\Lambda(x)$')
plt.yscale('log')
plt.legend()
plt.grid(True)
plt.savefig('plot2_Likelihood_Ratio.png')  # <-- ذخیره نمودار دوم
plt.show()

# --- Part 2: Unequal Priors ---
p_w1_part2 = 0.9
p_w2_part2 = 0.1
eta2 = p_w1_part2 / p_w2_part2

idx2 = np.argmin(np.abs(likelihood_ratio - eta2))
decision_boundary2 = x[idx2]

print(f"\nPart 2 - New Threshold: eta = {eta2:.2f}")
print(f"Part 2 - New Decision Boundary: x = {decision_boundary2:.2f}")


# --- Plotting for Part 2 ---
# Plot 2.1: PDFs with both decision boundaries
plt.figure(figsize=(12, 6))
plt.plot(x, pdf1, label=f'$p(x|w_1)$: Healthy')
plt.plot(x, pdf2, label=f'$p(x|w_2)$: Diseased')
plt.axvline(decision_boundary1, color='r', linestyle='--', label=f'Boundary 1 (Equal Priors): x = {decision_boundary1:.2f}')
plt.axvline(decision_boundary2, color='purple', linestyle=':', linewidth=2, label=f'Boundary 2 (Unequal Priors): x = {decision_boundary2:.2f}')
plt.title('Part 1 vs Part 2: Shift in Decision Boundary due to Priors')
plt.xlabel('Biomarker value (x)')
plt.ylabel('Probability Density')
plt.legend()
plt.grid(True)
plt.savefig('plot3_Boundary_Shift_Priors.png')  # <-- ذخیره نمودار سوم
plt.show()

# --- Part 3: Unequal Losses ---
p_w1_part3 = 0.5
p_w2_part3 = 0.5
lambda12 = 1
lambda21 = 5
lambda11 = 0
lambda22 = 0

eta3 = ((lambda12 - lambda22) * p_w1_part3) / ((lambda21 - lambda11) * p_w2_part3)

idx3 = np.argmin(np.abs(likelihood_ratio - eta3))
decision_boundary3 = x[idx3]

print(f"\nPart 3 - New Threshold: eta = {eta3:.2f}")
print(f"Part 3 - New Decision Boundary: x = {decision_boundary3:.2f}")

# --- Plotting for Part 3 ---
# Plot 3.1: PDFs with all three decision boundaries
plt.figure(figsize=(12, 6))
plt.plot(x, pdf1, label=f'$p(x|w_1)$: Healthy')
plt.plot(x, pdf2, label=f'$p(x|w_2)$: Diseased')
plt.axvline(decision_boundary1, color='r', linestyle='--', label=f'Boundary 1 (Base): x = {decision_boundary1:.2f}')
plt.axvline(decision_boundary2, color='purple', linestyle=':', linewidth=2, label=f'Boundary 2 (Priors): x = {decision_boundary2:.2f}')
plt.axvline(decision_boundary3, color='orange', linestyle='-.', linewidth=2, label=f'Boundary 3 (Losses): x = {decision_boundary3:.2f}')
plt.title('All Decision Boundaries')
plt.xlabel('Biomarker value (x)')
plt.ylabel('Probability Density')
plt.legend()
plt.grid(True)
plt.savefig('plot4_All_Decision_Boundaries.png')  # <-- ذخیره نمودار چهارم
plt.show()
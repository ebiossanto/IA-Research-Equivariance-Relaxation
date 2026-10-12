# Proven lower bounds for controlled directional failure

Let `Δ = E_equiv - E` denote reconstruction improvement.

## Universal bounds

1. **Endpoint bound**: `0 <= Δ <= E_equiv - E_free`.
2. **Discrete plateau**: because every directional defect is an integer multiple of `2^-n`, if
   `δ∞ < 2^-n`, then all directional defects are zero and `Δ = 0`.
3. **Rate-distortion bound**: every `k`-state representation satisfies
   `E >= h₂⁻¹(1 - log₂(k)/n)`; this is independent of equivariance.

## Partial-refinement family

Start from `2^r` exact coset fibres and refine `t` of them along one missing coordinate.
Let `A ⊆ F₂^r`, `|A| = t`, index the refined fibres. Then

- `Δ = t / (2^(r+1) n)`;
- `δΣ = |∂A| / 2^(r+1)`;
- `δ∞ = max_j |∂_j A| / 2^(r+1)`.

Harper's edge-isoperimetric inequality gives

`|∂A| >= t log₂(2^r/t)`.

Therefore

`δΣ >= n Δ log₂(1/(2 n Δ))`

and, since `δΣ <= r δ∞`,

`δ∞ >= (n/r) Δ log₂(1/(2 n Δ))`.

These are lower bounds **inside the one-coordinate partial-refinement family**. They are not yet
proved for arbitrary encoders. This distinction is essential to falsifiability.

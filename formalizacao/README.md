# CostEquivariance - Lean 4 formalization seed

## Scope

This project contains an `admit`/`sorry`-free formalization of:

1. translation-invariant fibres forming cosets of a subgroup;
2. global equivariance implying translation invariance;
3. the exact classification theorem in an abstract additive group;
4. the finite-grid plateau: defect below `1/N` must be zero;
5. a precise formal statement of Harper edge isoperimetry on the Boolean cube;
6. algebraic transfer from an edge-isoperimetric bound to total and maximum directional-defect lower bounds;
7. the endpoint-gap lower bound and a monotonicity schema.

## Important limitation

The coordinate-level theorem saying that the `n` labelled toggles generate every translation of
`(Fin n -> ZMod 2)` is the next formalization milestone. `Core.lean` currently packages the
classification under `GloballyEquivariant`; the manuscript proves that labelled-toggle exactness
implies this hypothesis for the binary hypercube.

The Harper edge-isoperimetric theorem is used as an explicit hypothesis in `Tradeoff.lean` rather
than re-proved. This makes the dependency auditable and keeps the file free of axioms and `sorry`.

## Build

```bash
lake update
lake build
```

The execution environment in which these files were generated did not contain Lean or Lake, so a
kernel build could not be run there. The source targets Lean 4.19/mathlib and must be validated in a
standard Lean environment before publication. Any build errors should be treated as engineering
issues, not silently bypassed with `sorry`.

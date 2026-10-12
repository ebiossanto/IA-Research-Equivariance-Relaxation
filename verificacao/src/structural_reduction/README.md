# Structural reduction research package

## Implemented
- strengthened approximate-action diagnostics: transition, involution, commutator;
- coordinate partial-refinement generator;
- pair-partition distance to the partial-refinement class;
- glued-quotient competitors;
- seeded stochastic adversarial search on Q4;
- CP-SAT template with one-hot encoders and deterministic compressed updates.

## Run
```bash
python src/run_experiments.py
```

The stochastic run is evidence, not proof. The CP-SAT template requires `ortools`.

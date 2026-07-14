# Proof-Adjusted Autonomy: A Decision Framework for AI Agents — Specification v1.0

**Author:** Michał Piszczek (ORCID: 0009-0000-5182-5756), CTO of Archdesk
**Version:** 1.0 · 2026-07-15
**Canonical:** https://piszczek.pl/proof-adjusted-autonomy
**License:** CC BY 4.0

## Abstract

Raw autonomy — the share of tasks an AI agent completes without human intervention — is the
metric reported on demo slides. It is not the metric an organization can deploy on. This
document specifies **Proof-Adjusted Autonomy (PAA)**: the share of completed work that an AI
system executes autonomously *and* supports with independent, reliable and timely evidence.
PAA is defined as a product of four conditional gates and is estimable directly from production
logs. The unresolved remainder is defined as **Proof Debt**, a measurable liability. The
specification gives factor definitions, an estimation procedure, honesty constraints, risk
tiering, and limitations, so the metric can be computed, reported, and argued with.

## 1. Motivation

Generation is abundant; proof is scarce. AI does not remove the cost of work — it moves the
cost from producing work to proving work is correct. An organization can only operationalize
the slice of AI capability it can independently prove. PAA measures that slice.

## 2. Definition

> **Proof-Adjusted Autonomy (PAA)** — the share of an organization's completed work that an AI
> system executes without human intervention and supports with independent, reliable and timely
> evidence.

```
PAA = P(A) × P(C|A) × P(R|A,C) × P(T|A,C,R) = P(A ∩ C ∩ R ∩ T)
```

Each factor is conditional on the previous gates; the chain multiplies without an independence
assumption.

## 3. The four gates

- **A — Autonomous execution.** The unit of work was completed without human intervention.
- **C — Complete evidence.** The result arrived with a full evidence package: intent, the set
  of artifacts touched, the operations performed, and the observable output.
- **R — Independent validation.** The evidence survived a mechanism *independent* of the one
  that produced it: deterministic tests, replay in an isolated environment, a different model
  family, or a human at irreversible boundaries. Self-validation is correlated confidence, not
  proof.
- **T — Timeliness.** The verified result landed inside the decision window. Proof arriving
  after the irreversible action is a post-mortem, not a safeguard.

## 4. Estimation procedure

Over a defined period and a defined unit of work (task, change, decision):

1. `P(A)` = completed_without_human / completed_total
2. `P(C|A)` = with_required_evidence / completed_without_human
3. `P(R|A,C)` = passed_independent_validation / evaluated_sample, where the sample is **random
   or complete** over the evidenced population
4. `P(T|A,C,R)` = verified_in_window / validated_total

`PAA = P(A) × P(C|A) × P(R|A,C) × P(T|A,C,R)`.

## 5. Proof Debt

```
ProofDebt(t+1) = max(0, ProofDebt(t) + GeneratedWork − ProvenWork − RejectedWork)
```

Proof Debt is the accumulated stock of AI-generated work whose verification cost, uncertainty
or liability is unresolved: unproven assumptions, missing artifacts, and decisions that cannot
be replayed. It is deferred liability, realized on the day an incident, audit or customer claim
asks the question.

**Capacity law.** Sustainable autonomy cannot exceed proof capacity; safe throughput equals
`min(generation rate, proof rate)`.

## 6. Honesty constraints

1. **Sampling.** `P(R|A,C)` must be estimated on a random or complete sample. Validating only
   easy-to-validate work yields a ceiling, not a measurement.
2. **Independence.** Gate R fails if the validating mechanism shares the producing mechanism's
   blind spots (e.g., the same model grading itself).
3. **Distinguishing evidence.** Evidence must distinguish success from the appearance of
   success (e.g., a before/after under an identical reproduction procedure), or it is theater.

## 7. Risk tiering

Proof burden should scale with risk, irreversibility and blast radius. 100% PAA is not the
goal; uniform proof requirements convert verification into bureaucracy.

| Tier | Example | Minimum gate |
|------|---------|--------------|
| Low | internal summary | trace (C) |
| Medium | reversible change behind review | C + R on sample |
| High | production deploy, payment, data deletion | C + R before execution + human at T |

## 8. Limitations

- PAA is an operational metric, not a verification mechanism; it reports whether mechanisms buy
  autonomy, it does not provide them.
- Factor definitions (what counts as "complete" evidence, the decision-window length) are policy
  choices and are meant to be contested and published, not treated as universal.
- PAA is a rate over a defined population; it is only as honest as the sampling behind gate R.

## 9. Relationship to prior concepts

- **AI Proof Gap** (Grant Thornton, 2026): documents that enterprises deploy AI faster than they
  can demonstrate accountability. PAA is the instrument that measures that gap from an
  organization's own logs.
- **Verifier's rule** (Jason Wei): predicts which tasks AI masters fastest (learning frontier).
  PAA measures how much of that mastery an organization can let act (deployment frontier).
- **Joule Wars** (Piszczek): the generation-side economics (intelligence per joule). PAA is the
  deployment-side counterpart (cost per verified task).

## References

- Grant Thornton, *Survey on the AI Proof Gap* (April 2026).
  https://www.grantthornton.com/insights/press-releases/2026/april/grant-thornton-survey-on-ai-proof-gap
- J. Wei, *Asymmetry of verification and Verifier's rule*.
  https://www.jasonwei.net/blog/asymmetry-of-verification-and-verifiers-law
- M. Piszczek, *Joule Wars*. https://piszczek.pl/joule-wars

## How to cite

Piszczek, M. (2026). *Proof-Adjusted Autonomy: A Decision Framework for AI Agents —
Specification v1.0.* https://piszczek.pl/proof-adjusted-autonomy

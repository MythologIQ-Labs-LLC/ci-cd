# Integrated assurance and economic decision framework

*Public working manuscript, evidence-restored edition. Rights reserved pending clearance. Independent technical and editorial review (by a qualified human or a separate agent) required before final publication; final publication not authorized.*


This synthesis is a reader-facing decision method, not a mandated policy or a claim of universal empirical superiority. It connects the ten chapters and the subsequent Chapter 8 experiments.

## Five questions, in decision order

| Question | Output | Chapters |
|---|---|---|
| What must be true for this transition? | Named obligations, intended outcome, applicable authority, failure consequences | 1, 7, 9 |
| What does existing evidence actually establish? | Subject and semantic inputs, oracle, environment, producer, freshness, attempt and trust boundary | 1, 3, 6 |
| Which routes are eligible? | Actual incumbent, narrow adequate alternatives, eligible full fallback and authorized HOLD; reject unsupported substitutions | 2, 5, 6, 9 |
| What do eligible routes consume and achieve? | Resource vector, elapsed and queue distributions, maintenance, failure/recovery, outcome denominators; explicit missingness | 2, 4, 5, 7, 8 |
| What would change the decision? | Discriminating tests, sensitivity, guardrails, monitoring, rollback, authorized acceptance and requalification triggers | 7, 9, 10 |

The order matters. A cost improvement cannot compensate for missing mandatory assurance. Conversely, qualifying two routes does not establish that switching is worthwhile. A valid HOLD protects admission but does not count as a delivered result.

## Evidence and decision model

For a transition t, let O(t) be its applicable mandatory obligations. For route r, record each obligation as supported, contradicted, or unknown, under the current authority and exact relevant subject. The route is eligible for admission only when all mandatory obligations are supported and required mechanisms or authorized substitutions are satisfied. A contradicted or unknown obligation requires repair, more evidence or an authorized non-admission disposition. This is a conceptual decision rule, not an assertion that complete obligation discovery is mechanically decidable.

For eligible routes, compare the resource vector (runner occupation, elapsed lead time, active human/agent effort, metered consumption, maintenance, recovery, transition and retirement costs) and separately compare admitted, deployed and verified user outcomes under common offered demand. Do not add seconds, money and labor without a declared valuation; do not double-count overlapping charges and allocated costs. Use a declared horizon and uncertainty ranges. Reject dominated alternatives only when their compared measurements and obligations are commensurable. If credible ranges reverse the choice, prefer further targeted investigation or retain a satisfactory incumbent pending evidence. An incumbent that fails a mandatory obligation may be retained for safe non-admission investigation or approved containment, not admitted as an eligible alternative.

Under a deliberately simplified same-unit cost model, a reusable receipt is economically favorable if execution avoided after accounting for residual reruns exceeds the additional discovery, key construction, receipt creation, transport, validation and amortized maintenance and transition overhead. That inequality is conditional on equal applicable assurance; the terms are not assumed independent or constant. Under concurrent execution, a reduction in aggregate CPU or job occupation need not reduce lead time. The reported constructed experiments summarized in [Chapter 8](../chapters/08-lifecycle-portfolio-economics.md) do not establish a calibrated production threshold.

## How to interpret provider records

| Tempting shortcut | Correct question | Interpretation |
|---|---|---|
| Count attempts as repeated verification | Which actual jobs or effects are present in each attempt, and which remain unknown? | An empty earlier roster does not establish either work or its absence. |
| Treat a job name or unchanged workflow as proof of equivalence | Which inputs and oracle determine the proposition? | Matching names are insufficient; inspect the actual consumed inputs. |
| Use job duration as billing or delivery time | Which interval, meter, critical path and outcome are observed? | The [technical evidence companion](../reference/08-evidence-companion.md) distinguishes these quantities. |
| Treat missing or malformed data as favorable zero | What is valid-empty, unknown, invalid or separately observed? | Keep invalid timestamps and missing rosters out of favorable zero totals; see [Chapter 9](../chapters/09-procedural-efficacy.md). |

The table gives conditional interpretation rules rather than sampled case results.

## Worked transfer case: a proposed documentation-only route

In a constructed scenario, a team proposes skipping documentation generation after an implementation change because no documentation file changed. The generator may consume implementation inputs, so matching workflow and job names do not establish unaffected evidence. Establish the dependency before reuse.

1. Identify the actual proposition, such as generated documentation and warning compliance for the intended integration subject.
2. Inventory consumed sources, flags, dependencies, toolchain and build inputs, and establish applicable authority. In this stipulated scenario the dependency inventory is incomplete.
3. Compare full execution, targeted applicable execution and evidence reuse only where semantic closure and trust are established. Preserve HOLD if mandatory evidence is missing.
4. Compare actual eligible alternatives using matched measurements. Separate job intervals from causal savings and billing.
5. Design positive and negative controls, including implementation-induced documentation failure, changed toolchain/context, stale receipt and unchanged applicable subject. These are proposed tests for the constructed scenario, not executed observations.

The proposed skip lacks adequate justification under the stipulated conditions. This does not establish that full CI is always necessary or that every documentation job consumes every source file.

This worked case is constructed for instruction. The original research examined the same kind of decision against historical observations rather than a stipulated scenario. The parts of that evidence cleared for this edition appear elsewhere: the Case P comparison of adjacent revisions with identical workflow source and matching job names in [Chapter 3](../chapters/03-change-propagation.md), and the Case O retry histories in [Chapter 8](../chapters/08-lifecycle-portfolio-economics.md) and its [evidence companion](../reference/08-evidence-companion.md). Further detail from those observations is held for disclosure review and is not reported here. The constructed case complements that evidence; it does not replace it.

## Exercise: choose a route under uncertainty

Constructed instructional case, not empirical data: an eligible full route costs 100 resource units per candidate. An eligible reuse route avoids 80 units of the full route's execution, retains 20 units of residual execution, incurs 30 units of additional receipt and validation overhead per candidate, and requires 400 units of one-time transition cost. Assume the routes have equal outcomes. At ten candidates, full costs 1000; reuse costs 10 × (30 + 20) + 400 = 900. At eight candidates the routes tie; under these stipulated costs, strictly lower reuse cost begins at nine. If receipt and validation overhead costs 60 rather than 30, reuse costs 1200 at ten candidates. If the receipt cannot support a mandatory obligation, neither favorable arithmetic nor an expected future volume makes the reuse route eligible.

Explain which assumptions require measurement and why aggregate resource units do not establish lead time. Then introduce a missing attempt roster: identify which accounting estimates must remain unknown. A reader should be able to distinguish economic uncertainty from an assurance failure.

## Apply the complete method

The [continuous Harbor Dispatch case](harbor-dispatch-case.md) and [worked decisions](harbor-dispatch-solutions.md) apply the five questions across all ten chapters using one constructed candidate ledger, including a favorable economic comparison and fallback cases that reverse it.

## Conclusion: engineering the delivery system

The central distinction throughout this book is between producing a change and establishing that it is ready to move through a particular transition. Development capacity creates options; qualification establishes bounded evidence; authorized delivery admits a candidate; deployment changes operational state; and outcome observation determines whether the intended benefit occurred. None of these achievements automatically establishes the next.

The first three chapters establish the evidentiary foundation: define the proposition, choose a qualification cadence that meets it, and invalidate evidence when its relevant inputs change. Chapters 4–6 extend that reasoning to system capacity, orchestration complexity and environment transfer. Chapters 7–9 connect those mechanisms to operational outcomes, lifecycle economics and legitimate authority. Chapter 10 turns the same scrutiny on a proposed engineering control rather than exempting it from the standard applied elsewhere.

Taken together, the chapters support a method of investigation, not a universally optimal pipeline. Start from the actual incumbent and mandatory obligations. Establish the admissible alternatives before comparing costs. Measure the relevant effects, not merely the activity of the mechanism. Prefer a simpler adequate alternative where the evidence warrants it, and retain an adequate incumbent where the case for change is unproven. When no route is adequately supported, preserve a lawful non-admission state and identify the missing evidence.

The strongest practical test of this method is whether it can lead to a decision its designer did not expect: a full run instead of reuse, a simpler procedure instead of a new control, or no architectural change at all. The research includes such counterexamples. It does not establish their frequency in production, nor does it establish a universal return on investment for automated qualification. Those questions require representative evidence and explicit outcome and cost boundaries.

A trustworthy delivery system is therefore not one that accumulates the most checks or produces the most green indicators. It is one whose consequential decisions can be explained in terms of the applicable obligations, the evidence actually available, the authorized action and the observed result. Improving that system means improving those relationships, not merely accelerating one of its components.

## Next steps and limits

Actual repeated executed-retry economics, independent remote trust, representative causal savings, native successor qualification and reader comprehension remain open. This framework is not an implementation instruction, release decision or publication approval.

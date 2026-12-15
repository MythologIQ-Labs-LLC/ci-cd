# Glossary of engineering terms

*Public working manuscript, evidence-restored edition. Rights reserved pending clearance. Independent technical and editorial review (by a qualified human or a separate agent) required before final publication; final publication not authorized.*


These definitions describe how this book uses its terms. They are not an external standards glossary or adopted organizational policy. Consult the linked chapters for conditions, examples and counterexamples. The [notation index](notation.md) covers mathematical symbols separately.

## Assurance, applicability and authority

| Term | Meaning in this book | Distinction |
|---|---|---|
| Admission | Legitimately permitting a specified transition for an exact subject. | Not necessarily deployment or realized value. |
| Assurance | Justified confidence in a bounded proposition based on applicable evidence. | Not a count of successful checks or an unconditional guarantee. |
| Authority | Legitimate current permission to decide or effect a particular transition. | Authentication establishes identity, not every permission. |
| Binding mechanism | A particular procedure or control required by applicable authority. | A technically adequate substitute is not automatically authorized. |
| Control | A mechanism intended to influence or constrain behavior. | A detector may report without enforcing. |
| Detector | A means of discovering a relevant violation or distinguishing outcomes. | The oracle specifies the expected result; the detector performs the observation. |
| Evidence | Retained observations or justified derivations supporting or contradicting a proposition in a defined scope. | An assertion or green status alone need not establish its claimed proposition. |
| Evidence applicability | Whether evidence may legitimately support the current proposition, subject, context and authority. | Historical truth can persist after applicability expires. |
| Evidence invalidation | Loss of a condition needed for reliance on existing evidence. | Not necessarily evidence that the original observation was false. |
| Evidence receipt | A record binding a claim to its subject, context, result and producer, as supported by the record contract. | Structural validity does not itself authenticate execution. |
| Exception | An authorized, bounded departure from a specified requirement or mechanism. | Not a general permission to bypass unrelated obligations. |
| Freshness | Temporal applicability under specified state, trust and authorization conditions. | Not synonymous with retention period or fixed age. |
| HOLD | A non-admission disposition pending evidence, repair or legitimate authority. | Neither a delivered result nor necessarily a detected technical failure. |
| Independence | Separation relevant to the failure mechanism, evidence production, oracle or decision under examination. | Different agents, keys or machines do not alone establish independence. |
| Obligation | A condition that must be established or a binding requirement that must be satisfied for a transition. | The workflow or job satisfying it is a separate mechanism. |
| Oracle | A standard for judging whether observed behavior meets the intended property. | More executions of a wrong oracle do not repair it. |
| Proposition | A bounded assertion about a specified subject and context that evidence may support or contradict. | A pass is not a proposition about all product properties. |
| Provenance | Information about the origin, identity, production and custody of evidence. | Provenance does not automatically prove technical correctness. |
| Qualification | Obtaining and evaluating the applicable evidence needed for a specified transition. | Distinct from the authorized admission decision. |
| Semantic dependency closure | The complete set of relevant influences required to determine a proposition under the declared context. | A declared graph is not proof of complete discovery. |
| Subject | The actual candidate, artifact, integrated revision or state about which a proposition is made. | A branch name, job label or run identifier is not always an exact subject. |
| Trust boundary | The separation across which evidence, authority or effects require justified reliance. | Running elsewhere is not sufficient to establish independent trust. |

Read [Chapters 1](../chapters/01-assurance-opening.md), [3](../chapters/03-change-propagation.md), [6](../chapters/06-execution-environment-equivalence.md) and [9](../chapters/09-procedural-efficacy.md) for the foundations.

## Delivery, execution and recovery

| Term | Meaning in this book | Distinction |
|---|---|---|
| Development boundary | Manuscript shorthand for turning accepted scope into an implemented candidate with applicable implementation evidence. | Not an industry-standard metric; acceleration requires a comparator. |
| Delivery boundary | Manuscript shorthand for unique eligible scope qualified and legitimately admitted as a deliverable. | Not a token count, PR count or deployment metric. |
| Artifact | The identified bytes a build produces and later steps consume. | A name or version label is not an identity. |
| Attempt | A distinct effort or provider-recorded attempt within a declared identity scheme. | An increased attempt number does not prove repeated executed work. |
| Baseline | The actual reference route, population, subject or state used for a comparison. | Not an imagined inefficient incumbent. |
| Build | Producing an artifact once from identified inputs and recording its digest. | Building is not qualification; a reproducible build can reproduce a wrong artifact. |
| Candidate | A proposed unit of change subject to qualification and decision. | Attempts at the same scope need not be new arrivals. |
| Cadence | Timing and grouping of qualification work relative to decisions. | Distinct from which detectors or obligations are selected. |
| Deployment | Placement at an intended target; record authorization and actual target state separately from the attempt. | Artifact creation, placement, exposure and verification are distinct events. |
| Evidence reuse | Reliance on previously produced evidence after establishing current applicability and permission. | Cache restoration or repeated job names are insufficient by themselves. |
| Exposure | The extent to which intended or unintended consumers can encounter the candidate behavior. | Deployment alone does not measure exposure. |
| Full fallback | Broader qualification used when narrower applicability cannot be established. | Cannot repair a wrong oracle or manufacture authority. |
| Idempotency | Under a specified effect contract, repeated application does not introduce an unintended additional effect. | Duplicate event IDs alone do not establish correct effect semantics. |
| Promotion | Moving the same verified bytes to a further environment or channel. | Rebuilding per environment is not promotion. |
| Readback | Observing, through the target itself, what it serves after a deployment. | A step's own exit status is not readback. |
| Realized value | Observed user or organizational outcomes against the intended objective and applicable comparator. | Learning may have value without release; deployment count is not benefit. |
| Recovery | Verified restoration of required behavior, state and access after an adverse event. | Rollback completion alone does not prove recovery. |
| Release | Identified bytes recorded for an intended channel, with version and interface. | Not installation or deployment. |
| Rollback | Returning a target to a prior release. | Not by itself recovery of state, data or effects. |
| Speculation | Starting work before its eventual subject or admission position is settled. | Superseded speculative work remains a resource cost. |
| Supersession | Replacement of an earlier candidate, decision or evidence context by a later one. | Does not erase earlier consumption or establish cancellation of remote effects. |
| Verified deployment | Authorized placement at the intended target with applicable operational verification, the book's accelerated-deployment endpoint. | Neither a rollout attempt nor placement alone establishes this endpoint; not necessarily sustained user value. |
| Work in progress (WIP) | Unfinished unique scope within a declared system boundary. | Not the number of retries, tokens or jobs. |

Read [Chapters 2](../chapters/02-qualification-cadence.md), [4](../chapters/04-agentic-development-saturation.md), [5](../chapters/05-pipeline-complexity.md) and [7](../chapters/07-product-quality.md).

## Measurement and economic evaluation

| Term | Meaning in this book | Distinction |
|---|---|---|
| Aggregate occupation | Sum of selected interval lengths; label the interval type and units. | Concurrent intervals count separately; not necessarily CPU or billed time. |
| Busy-time union | Length of the union of selected intervals. | Not a scheduler critical path. |
| Envelope | Earliest start to latest end for a specified nonempty valid interval roster. | Not the provider run-record span or lead time. |
| False admission | Permission to proceed despite a violated or unestablished required condition under the applicable oracle and decision contract. | Requires a defined obligation and comparison to the expected disposition. |
| False hold | Withholding an otherwise eligible transition contrary to the applicable decision contract. | A correct HOLD on missing evidence is not a false hold. |
| Feasible set | Alternatives meeting the defined mandatory assurance, authority, hazard and procedural constraints for the intended outcome. | A cheaper ineligible route is not a feasible economic competitor. |
| Lifecycle cost | Cost across a declared horizon, including execution, coordination, maintenance, failures, transition and retirement where relevant. | Distinguish resource units, cash charges, opportunity cost and consequences. |
| Marginal contribution | Incremental evidence or cost change relative to an existing portfolio or route. | Not the standalone detection count or standalone cost. |
| Metered usage | Quantity measured by the actual provider or resource accounting contract. | Not necessarily identical to observed job duration or the billed charge. |
| Offered demand | Unique scope presented to a defined system during the observation horizon. | Includes unfinished and refused work; not just successful delivery. |
| Overlap excess | Aggregate selected interval lengths minus their union length. | Multiplicity-weighted; not simply time when two jobs overlap. |
| Pareto dominance | No worse on all comparable specified dimensions, and better on at least one, within the eligible set. | Requires compatible scope and adequately established measurements. |
| Provider run-record span | Difference between selected provider run-record timestamps, as explicitly defined. | Not the union or envelope of actual job intervals. |
| Throughput | Unique completed scope per unit time at a named endpoint. | Development, admission, deployment and user outcomes have different denominators. |
| Uncovered interval | Envelope minus busy-time union of selected intervals. | Not automatically measured queue delay or idle runner allocation. |
| Valid-empty | A valid observation with no returned items or findings in the specified scope. | Distinct from invalid, unsupported, unavailable and unobserved; does not prove zero actual cost. |

Read [Chapters 1](../chapters/01-assurance-opening.md), [4](../chapters/04-agentic-development-saturation.md), [8](../chapters/08-lifecycle-portfolio-economics.md) and the [technical evidence companion](08-evidence-companion.md).

[Notation](notation.md) · [Integrated decision framework](../practice/integrated-decision-framework.md) · [Contents](../README.md)

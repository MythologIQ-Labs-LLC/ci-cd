# Continuous engineering case: the Harbor Dispatch delivery system

*Public working manuscript, evidence-restored edition. Rights reserved pending clearance. Independent technical and editorial review (by a qualified human or a separate agent) required before final publication; final publication not authorized.*

*Constructed instructional scenario*

Harbor Dispatch is a fictional dispatch service, not an anonymized customer or a report of actual experiments. All observations, costs, policies, failures and candidate identifiers below are stipulated for teaching. The arithmetic is reproducible; the assumed behavior is not empirical evidence. Do not add these counts to the research results.

## The problem

The team maintains a Linux dispatch service, a separately distributed Windows uploader, a shared message schema with generated reference documentation, and a database migration/integration suite. Management wants faster qualified delivery after introducing AI-assisted implementation. The team has a working but expensive qualification route, a limited review queue, and a requirement to avoid accepting corrupted messages or unsafe migrations. Its customer objective is successful dispatch, not a green CI dashboard.

The actual incumbent in this scenario runs all four checks for every offered candidate, even when a detector could be applicable to unchanged inputs. The four checks run concurrently on separate available workers and have the stipulated intervals below. The model assumes identical intervals for each full qualification, including the held candidates; no early cancellation, repeated execution or queue time is included in these intervals.

| Detector / check | Required proposition | Full route interval (minutes) |
|---|---|---:|
| Schema documentation | Generated reference matches the schema and documented interface constraints | 0–10 |
| Linux service tests | Selected service behavior satisfies the defined regression oracle | 0–20 |
| Windows installation | Exact uploader package installs and runs on its supported Windows target | 0–30 |
| Migration and integration | Supported database transition and message interoperability satisfy the oracle | 0–40 |

The fictional policy requires evidence for all four propositions before admission. It explicitly allows previously qualified evidence for an unchanged component projection when a validated dependency inventory, target equivalence, receipt integrity, producer trust and current authority establish applicability. This is not permission to skip required work based on file names. The authorized admission decision is distinct from technical qualification; the separate deployment policy requires target verification and progressive exposure. Neither the advice nor the model changes these policies.

## 1. Assurance: establish what each detector contributes

Read [Chapter 1](../chapters/01-assurance-opening.md). A stipulated four-fault challenge population produces this detector matrix; 1 means detection, 0 means a known miss in this constructed example.

| Fault | Schema docs | Linux tests | Windows install | Integration |
|---|---:|---:|---:|---:|
| Incorrect Linux diagnostic | 0 | 1 | 0 | 0 |
| Schema documentation drift | 1 | 0 | 0 | 1 |
| Windows install failure | 0 | 0 | 1 | 0 |
| Migration failure | 0 | 0 | 0 | 1 |

**Decision 1:** A developer proposes retiring Windows installation because failures are supposedly rare. Calculate the full and reduced detection fractions on the stated population. Explain why overlapping schema detection is not enough to retire either schema or integration obligations. Identify what the population cannot tell you about production risk.

## 2. Cadence: change the timing before removing evidence

Read [Chapter 2](../chapters/02-qualification-cadence.md). The team observes the constructed intervals above and proposes a narrower route for isolated Linux diagnostic edits. A fast local diagnostic may be useful before admission, but it is not a substitute for evidence required by the fictional policy. Qualification is bound to the intended integration subject.

**Decision 2:** Calculate aggregate job minutes, busy-time union, envelope and overlap excess for the full route. Would eliminating the 10-minute schema job reduce the envelope? Explain why the result does not establish billed usage or a real delivery-time gain. Propose when local diagnostic work and final qualification should occur, including what invalidates early evidence.

## 3. Invalidation: decide which receipts survive

Read [Chapter 3](../chapters/03-change-propagation.md). The team inventories these directed influences:

- Linux diagnostic source and Linux-specific toolchain → Linux service tests.
- Shared schema and generator → documentation, Windows packaging, Linux decoding and integration.
- Windows uploader source, packaging inputs and Windows toolchain → Windows installation.
- Migration source, database version and shared schema → migration/integration.

This is a proposed inventory for the fictional system; absence of an edge is not independent evidence that the dependency cannot exist. For the twelve isolated Linux diagnostic candidates C01–C12, the scenario stipulates that the relevant component projections, independent receipt producer, targets and policy are checked and unchanged for the other three propositions. Their Linux check runs again. C13 changes shared schema. C14 initially has unresolved dependency applicability, then takes the full route after qualification prerequisites are established. C15 changes the Windows installer.

**Decision 3:** Specify the affected checks for C13 and the correct action for C14 while its dependency closure is unknown. Explain why C01–C12 may use the narrower route only under the stipulated verified conditions, not because the edited files have a convenient name.

## 4. Saturation: do not manufacture a larger queue

Read [Chapter 4](../chapters/04-agentic-development-saturation.md). During five days, four unique candidates enter daily. The team could implement eight daily but can admit at most four daily, with authority and qualification available. The case's retained outcome ledger has eighteen admitted candidates and two held. Both holds remain unfinished, with no terminal abandonment.

A proposed alternative intake policy accepts eight new unique candidates daily for five days while the admission bound stays four. This is a separate hypothetical capacity stress, not an observation of the twenty-candidate campaign.

**Decision 4:** Reconcile unfinished scope for the constructed case and establish the minimum inventory increase under the hypothetical stress. Distinguish an admission upper bound from an achieved throughput. Propose a sensible intake and capacity intervention.

## 5. Complexity: price a real mechanism, not a promise

Read [Chapter 5](../chapters/05-pipeline-complexity.md). A proposal adds a scoped qualification mechanism to validate component receipts. The full route costs 100 normalized resource units; the scoped route runs 20 units of Linux work and adds 25 units of receipt discovery and validation. Fixed transition and maintenance over the comparison horizon cost 400 and 100 units respectively. These are assumed compatible valuations, not dollars, provider bills or measured labor. The unit conversion stipulates one unit per full-route job-minute; the non-runner categories use a separately assumed common valuation.

C14 uses full qualification before any scoped overhead is incurred in the base case. An unknown or invalid receipt discovered after validation can instead impose both the validation cost and the full rerun. The team considers a broad orchestrator but has not measured its incremental benefit or recovery burden.

**Decision 5:** Describe the smallest adequate mechanism and its failure contract: authentic receipt, exact component subject, applicable environment, current authority, missing dependency, invalid signature, changed oracle, stale integration subject and duplicated effect. Explain when a failed validation should escalate to full qualification and when full execution is insufficient.

## 6. Equivalence: test the actual distribution

Read [Chapter 6](../chapters/06-execution-environment-equivalence.md). C15 changes the Windows installation package. A developer offers passing Linux unit tests as replacement evidence. The Windows proposition concerns actual installation and operation of the changed package on the supported target, so the offer does not establish it. For C01–C12, reuse of Windows evidence is instead stipulated to have a validated unchanged Windows package projection, matching target, trusted receipt and permission. The scope is not transferable to C15.

**Decision 6:** Write the minimum target-specific evidence needed for C15. Contrast reuse of evidence about the exact unchanged package with an attempted replacement of Windows installation by Linux tests. Identify what an authentic signature can and cannot prove.

## 7. Product outcome: the release that did not work

Read [Chapter 7](../chapters/07-product-quality.md). C16 changes a deployment configuration and passes pre-admission qualification. During authorized canary exposure, the first 100 observed requests produce four errors. The stipulated stop rule triggers at three or more errors in the first 100. During the delay before exposure actually stops, another 50 requests produce two errors. The previous version is restored and 100 subsequent observed requests have zero errors; the scenario stipulates restoration was verified for the defined prior-version behavior and state, not that all future risk disappeared. C16 is not a successful delivery to users merely because its rollback succeeded.

**Decision 7:** Count the observed errors through effective stop. Distinguish the stop request from effective containment. Describe the evidence needed to justify restoration and what zero errors in the recovery sample cannot establish. Do not treat recovered prior-version behavior as successful delivery of C16.

## 8. Portfolio economics: compare eligible outcomes

Read [Chapter 8](../chapters/08-lifecycle-portfolio-economics.md). The [machine-readable ledger](harbor-dispatch-case.json) records twenty offered candidates: twelve use scoped qualification and eight full qualification. It stipulates that the full incumbent and scoped alternative would have the same pre-admission evidence, dispositions and downstream outcomes for this cohort. This equality is an assumption, not a measured result. The two routes both process the two held candidates. The compared resource categories are limited to qualification, transition and maintenance. Other costs and actual billings are unobserved.

| Quantity | Stipulated value |
|---|---:|
| Offered candidates | 20 |
| Scoped-route candidates | 12 |
| Full-route candidates | 8 |
| Full route, per candidate | 100 units |
| Scoped route execution, per candidate | 20 units |
| Scoped overhead, per candidate | 25 units |
| Transition / horizon maintenance | 400 / 100 units |

**Decision 8:** Compute baseline and alternative cost, net difference and the number of scoped candidates needed to break even. Then suppose five of the twelve lose applicability, with full qualification still eligible. Compare detection of this change before spending validation overhead with detection after spending 25 units on each of the five. Keep total offered demand and the other assumptions constant. Decide whether this establishes a financial ROI or an elapsed-time improvement.

## 9. Governance: separate evidence from permission

Read [Chapter 9](../chapters/09-procedural-efficacy.md). C19 fails the Linux regression oracle. C20 passes qualification but the required admission authority is unavailable. Both remain held. A proposed broad exception would permit admission of both to clear the queue. The case's authority has not granted it.

**Decision 9:** Give the distinct dispositions and next actions for C19 and C20. Would a new green workflow repair either problem? Identify which outcome is technical and which is an authority boundary. Explain why the fictional policy cannot be changed by a tool reporting a lower cost.

## 10. Capstone: choose the control you actually need

Read [Chapter 10](../chapters/10-engineering-control-evaluation.md). The final constructed ledger contains eighteen admitted candidates, sixteen deployment attempts, fifteen verified candidate outcomes, one failed candidate with verified prior-version recovery, two admitted but not deployed, and two held. No actual user or organization supplied this data. A broad advisory control, a narrow receipt validator, and the full incumbent are available for consideration; only the narrow route has the stipulated cost parameters above. No actual tool has been installed or evaluated.

**Decision 10:** Write a conditional engineering decision: choose among the actual full incumbent, narrow receipt validation, a broader advisory/control suite or HOLD for an unresolved candidate. Specify a reversible pilot, mandatory positive and adverse controls, stop criteria, outcome denominators, evidence that would reverse your decision, and the limits of the cost comparison. Do not recommend the broad control merely because it is described in the book.

## Executable companion

[Laboratory 1](labs/assurance.md) exercises a smaller synthetic receipt and detector model, including a deliberate hidden-dependency failure. Its fifteen fixture scenarios are separate from the twenty-candidate ledger; do not pool the counts.

[Laboratory 2](labs/cadence.md) explores cadence and capacity in three separate constructed submodels. Their counts do not extend the case ledger.

[Laboratory 3](labs/environment.md) exercises local archive execution and proposition-specific equivalence. It is not a native installation of the fictional Windows uploader.

[Laboratory 4](labs/recovery.md) and [Laboratory 5](labs/governance.md) exercise local containment and governance mechanisms. Their constructed cases are separate from the twenty-candidate ledger.

## How to use this case

Record your decisions before consulting the [worked solutions](harbor-dispatch-solutions.md). Each answer should identify the applicable obligation, evidence boundary, legitimate authority, eligible routes, compared costs and actual endpoint. The [integrated decision framework](integrated-decision-framework.md) connects these steps. All ten lessons operate on one fictional system, but the hypothetical intake stress and economic sensitivities are alternate scenarios, not additional observed campaigns.

[Contents](../README.md) · [Glossary](../reference/glossary.md) · [Notation](../reference/notation.md)

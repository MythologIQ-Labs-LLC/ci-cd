# Mathematical notation and reading guide

*Public working manuscript, evidence-restored edition. Rights reserved pending clearance. Independent technical and editorial review (by a qualified human or a separate agent) required before final publication; final publication not authorized.*


Mathematical symbols are local to a model unless expressly shared. This index maps all 50 displayed equation blocks in the ten reader-facing chapters in this edition. It does not replace their derivations, assumptions, units or source evidence. Symbols belong to the model in which they are defined. In particular, G in Chapter 2 counts groups, while G in Chapter 8 denotes economic gain or an interval gap; check units before transferring a formula.

## Shared interval accounting (Chapters 2 and 8)

| Symbol | Meaning | Unit |
|---|---|---|
| s_j, f_j | Start and finish of observed interval j | Timestamp in a common time basis |
| A | Sum of selected interval lengths | Job-seconds or log-span seconds, as labeled |
| U | Union length of selected intervals | Seconds |
| E | Envelope: latest finish minus earliest start | Seconds |
| O | A − U, multiplicity-weighted overlap excess | Seconds |
| G | E − U, uncovered envelope interval | Seconds |

For valid nonempty rosters, A = U + O and E = U + G. For an empty roster there is no observed envelope; a numeric zero serialized by a particular implementation is a convention, not evidence of zero cost. Invalid intervals can prevent complete totals. A provider run-record span is a distinct quantity; invoice, metered usage, CPU time, attentive labor and end-to-end lead time are also distinct. See the [technical evidence companion](08-evidence-companion.md).

## Model index

| Chapter (displayed blocks) | Symbols and expression families | Conditions to retain |
|---|---|---|
| [1. Assurance](../chapters/01-assurance-opening.md) (7) | F fault population; S detector portfolio; w_f case weight; D(f,j) observed detection; A_F(S) weighted detection fraction; ΔA_j and R_j addition/removal contributions; W_D/W_M/W_U known detected/missed/unknown weights; n,d,q,r Euclidean division; C_H and ΔC_j lifecycle/incremental cost; B_j conditional avoided loss, p_k scenario weights, escape probabilities, L_k consequence. | Positive total case weight, same applicable population, explicit unknowns; Euclidean example requires n ≥ 0 and d > 0; avoid assuming independence or empirical prevalence; cost categories must not overlap. |
| [2. Cadence](../chapters/02-qualification-cadence.md) (5) | b batch size; S(b)=s+m(b)+g(b) initial cost; q_b failure probability and D_b additional failure cost; λ arrival rate, formation delay; ΔW work difference and G groups cleared before full qualification; interval accounting above. | Equally spaced arrivals for formation formula; fixed non-speculative two-group example for ΔW; G in that example is a group count, not seconds. |
| [3. Invalidation](../chapters/03-change-propagation.md) (4) | G=(V,E) influence graph, D changed nodes, A_G(D) reachable affected set; true/declared edge containment; N comparable events, f full cost, t scoped execution, d overhead, M fixed cost; full/scoped cost and crossover. | Reachability proof requires true edges included; discovery not guaranteed; stationary illustrative costs with comparable obligations. |
| [4. Saturation](../chapters/04-agentic-development-saturation.md) (10) | A(t),D(t),X(t),W(t) unique arrivals/admitted/abandoned/unfinished; L inventory, λ throughput, T residence; Q/T throughput bound, m_j slots and d_j slot-time; W_q, c_a²,c_s²,ρ,S queue approximation; N_K,p,K retry model; q_1,q_2 and M_1,M_2 joint miss; e_t,k,d feedback; x*,m_g,m_r,d_g,d_r,α capacity transfer; ΔF and p,t,f,a,b,s,g review-repair model; D_t,K_t,R_t maintenance liability stock, W_t,A_t,Q_t,X_t work stock. | Consistent scope and boundary; Little's relation under stable long-run conditions; capacity bound not guarantee; single-server queue approximation with ρ < 1; IID retry assumption only for that model; feasible capacity transfer; maintenance D_t is not admitted scope D(t). |
| [5. Complexity](../chapters/05-pipeline-complexity.md) (2) | B(N)=N(b−m)−F incremental net benefit; N attempts and r retry limit in expectation formula. | Common cost units and comparable outcomes; distinguish candidate count N in the first model from random attempt count N in the second; repeated failures need not be independent. |
| [6. Equivalence](../chapters/06-execution-environment-equivalence.md) (2) | C compatible target states, c target state, Q(c) mapped source proposition, P_O(c) required target proposition; N items, b incumbent cost, a alternative cost, M fixed transition. | Nonempty compatible state set, justified mapping, source evidence actually establishes proposition, authority and complementary obligations; cost inequality conditional on eligibility. |
| [7. Quality](../chapters/07-product-quality.md) (6) | s transition, R required properties, U(s) authority, H(s) hazard constraints, A_r(s) evidence; E[H] expected harm count, λ_g(t),x_g(t),p_g(t),τ,T cohort exposure; P(0),p,d,n independent detection model and upper bound; N,K,n finite population sampling; V_s,δ_t,B_s,C_s,L_s discounted value. | Unknown mandatory evidence not true; harm intensity and exposure assumptions; fixed sample, independent opportunities, known positive sensitivity and no false positives for bound; finite population sampling distinct; no compensation for mandatory constraints. |
| [8. Economics](../chapters/08-lifecycle-portfolio-economics.md) (9) | A,U,E interval accounting; K known subtotal, [l,u] missing signed component bounds; S common cost, c_i detector cost, H_i validation cost, M fixed cost, I invalidated indices; Q_k window quota and q_i action charges; G=pqL−k−f optional-control gain; a,b,j joint detection; CVaR_95 binary loss q,L and fixed k; EVPI, a action, θ state, L loss; ΔV,I_0,B_t,C_t,d,R_H discounted incremental value. | Explicit meter rule and horizon; signed missingness; repeat/reuse costs use a common baseline; optional assurance compared only after mandatory obligations; tail loss includes fractional quantile mass; EVPI uses declared probability model and action set; discount rate per period. |
| [9. Governance](../chapters/09-procedural-efficacy.md) (2) | E eligibility; T technical evidence, A authority, P procedure, D authorized decision, F freshness/effect conditions; ΔV=(L_1−L_2)−(C_2−C_1). | Every mandatory condition must hold; missing authority is not a cost penalty; same required outcome and compatible loss/cost units. |
| [10. Methods illustration](../chapters/10-engineering-control-evaluation.md) (3) | Constructed mean before/after assigned minutes; B=Nfad v−K with offered events N, refusal fraction f, attribution a, difference d, value v, incremental cost K; C_manual, C_narrow, C_broad with N events, C complex-event count and M maintenance. | Constructed arithmetic illustrates a descriptive contrast; no causal gain inferred; modeled parameters and eligible alternatives stipulated, not calibrated performance. |

## Frequently confused symbols

| Symbol | Local meanings that must not be merged |
|---|---|
| A | Interval occupation; chapter 1 indexed detection fraction; chapter 4 arrivals; chapter 7 evidence predicate; chapter 9 authority. |
| D | Detector outcome function; changed nodes; admitted scope or maintenance liability; authorized decision. |
| E | Envelope; graph edge set; expectation operator E[·]; eligibility. |
| G | Uncovered seconds; groups cleared; graph; optional net gain. |
| H | Horizon; hazard constraint or harm count; validation cost indexed by detector. |
| L | Inventory; loss/consequence. |
| N | Offered events, finite population size, or random attempt count. |
| p, q, d | Probabilities, sensitivity, divisor, service demand, delay or discount rate depending on model. |
| T | Time horizon/residence or technical evidence predicate. |

Use descriptive names and explicit units when transferring equations into engineering tools. Before applying a formula, identify its denominator, the population, the scope of evidence, which parameters are measured versus assumed, and whether the intended result is a bound, identity, model estimate or decision predicate.

[Glossary](glossary.md) · [Contents](../README.md)

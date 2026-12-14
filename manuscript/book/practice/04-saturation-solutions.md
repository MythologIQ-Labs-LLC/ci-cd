# Chapter 4: Worked solutions and feedback

## Exercise 1. Account for unique scope

Final inventory = 5+20−12−2=11. Twelve unique admitted items is the delivery numerator for the stated boundary. Thirty attempts measure implementation activity, including possible retries and duplicates. Do not count abandoned scope as admitted, or exclude its resource consumption.

## Exercise 2. Locate capacity

The initial upper bound is six items per day. Doubling generation does not change it. Raising review to nine makes qualification at eight the limiting bound. Precedence, variability, stale work, shared resources and actual evidence can reduce realized throughput below the bound.

## Exercise 3. Recognize a WIP illusion

The active inventory decreases, but under the constructed control total residence and admissions are unchanged. Staging could still reduce coordination, contention, active attention demands or stale work; measure those benefits and the cost of dispatch. Retain waiting backlog in system residence. A smaller active queue alone does not establish faster delivery.

## Exercise 4. Evaluate duplicate attempts

The Fréchet bounds give max(0,0.2+0.2−1)=0 and min(0.2,0.2)=0.2. Independence gives 0.04. Model vendors may share requirements, source, training assumptions, tools or a wrong oracle. Establish relevant complementary detection with independently justified expected results and positive controls rather than assume probabilistic independence from branding.

## Exercise 5. Challenge feedback

With zero delay, |1−1.5|=0.5<1, so the stylized local linear model converges. With one-step delay, k=1.5 exceeds the strict 0<k<1 stability range. Real controllers have variable capacity, constraints, uncertain measurements and nonlinear responses; the example cannot prescribe a production gain.

## Exercise 6. Allocate capacity

The two-stage crossing is (12−6)/(1+1)=3, giving nine items per day at both stages. Qualification caps overall throughput at eight, first reached at transfer two (generation ten, review eight). An independent reviewer requirement, training requirement or owner authorization can make transfer infeasible; available generation capacity is not equivalent to authority. Actual throughput may fall below the bound.

## Exercise 7. Interpret review outcomes

The absolute escape count indicates how many planted faults escaped in the observed run; the conditional share describes composition among admitted items. Neither alone establishes improved delivery or assurance. Inspect offered, processed, correct, false-admitted and unfinished items, mandatory obligations, adjudication and induced regressions. Compare complete costs and intended outcomes; do not monetize assumed losses as observed value. A policy that violates an applicable mandatory condition is outside the feasible set.

## Exercise 8. Reason about sustained work

With no modeled interest, feature-first can spend nearly the entire budget on feature work; reservation displaces that work. With positive interest, accumulated liability raises later service demand, so verified maintenance can preserve future capacity. The model assumes divisible work, specific debt creation and retirement costs, perfect maintenance and no uncertainty or fatigue; actual liabilities, horizon and maintenance efficacy require evidence. Mandatory obligations cannot be deferred to create the comparison.

## Exercise 9. Design a real comparison

Define equivalent accepted scope, actual candidate/base, oracle, target, governing authority and native resource boundary. Match or randomize eligible tasks with adequate separation of independent and coupled work, and retain model version and initial conditions. Measure unique correct admissions, unfinished and failed attempts, active resources, residence, actual billing and a relevant deployment or user outcome. If extra concurrency generates more candidates but no more qualified scope and adds cost or invalidation, no change can be justified. A missing measurement may require hold rather than a winner. No live CI or policy change is authorized by the exercise.

## Exercise 10. Read a bounded queue result

Both rows reconcile. Unbounded intake: 0 rejected + 5 useful + 19 late = 24, with no withdrawn, cancelled or wasted requests. Bound: 11 rejected + 13 useful = 24, with nothing late. Per 100 service minutes, unbounded intake delivers 5/240 × 100 ≈ 2.08 useful requests and the bound 13/130 × 100 = 10. Under sustained overload the bound delivers more useful work for about half the service.

That does not generalise. In the bursty workload, with the same mean rate as the 2× sweep, unbounded intake delivers 9 useful and 3 late requests for 120 minutes, and the bound 6 useful with 6 rejected for 60 minutes. In the single burst of six, the figures are 3 useful and 3 late for 60 minutes against 2 useful and 4 rejected for 20. In both, the bound is still more efficient per service minute (10 per 100 against 7.5 and 5), but it delivers fewer useful requests, and the worker time it saves is simply idle in this model. With two workers it rejects nothing at 4× or in the bursty workload, and in the single burst it delivers 4 useful requests against 6. Whether a bound helps depends on the arrival pattern, on capacity and on what a rejected request costs compared with a late one.

The model counts the 11 rejected requests and then forgets them. It does not record that the demand still exists for whoever offered it, that real requesters often retry (adding arrivals, as section 3's retry discussion warns), what rejection costs them, or whether a late result would still have had value; the 30-minute deadline is a modelling choice. The bound is also global, and in the two-tenant workload it rejected both of tenant B's requests. A defensible proposal would name the overload it targets, measure real service times and the value of late work, say where rejected work goes and how retries are limited, and test bursty arrivals and per-tenant shares before adoption. Check every figure here against the `R-m4`, `B-m2`, `Q2-burst` and `Q5-tenants` rows of `proofs/results/admission-queues.json`, with `workers` 1 and 2.

[Return to Chapter 4](../chapters/04-agentic-development-saturation.md)

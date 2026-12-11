# Chapter 4: Worked solutions and feedback

*Public working manuscript, based on v0.20. Rights reserved pending clearance. Qualified human technical and editorial review required before final publication; final publication not authorized.*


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

With no modeled interest, feature-first can spend nearly the entire budget on feature work; reservation displaces that work. With positive interest, accumulated liability raises later service demand, so verified maintenance can preserve future capacity. The model assumes divisible work, specific debt creation and retirement costs, perfect maintenance and no uncertainty or fatigue. To calculate a crossover, specify initial liability and unfinished demand, the horizon, period budget, baseline service cost, marginal liability cost, new liability per admitted feature, maintenance cost and retirement efficacy, the reservation rule, operation order and the outcome being compared. Actual liabilities and maintenance efficacy require evidence. Mandatory obligations cannot be deferred to create the comparison.

## Exercise 9. Design a real comparison

Define equivalent accepted scope, actual candidate/base, oracle, target, governing authority and native resource boundary. Match or randomize eligible tasks with adequate separation of independent and coupled work, and retain model version and initial conditions. Measure unique correct admissions, unfinished and failed attempts, active resources, residence, actual billing and a relevant deployment or user outcome. If extra concurrency generates more candidates but no more qualified scope and adds cost or invalidation, no change can be justified. A missing measurement may require hold rather than a winner. No live CI or policy change is authorized by the exercise.

[Return to Chapter 4](../chapters/04-agentic-development-saturation.md)

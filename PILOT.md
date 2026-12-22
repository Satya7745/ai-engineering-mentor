# Pilot plan • Can a shopping assistant catch a changed order?

A worked example for a customer workshop. All numbers below are illustrative targets or synthetic inputs. Replace them with observations and agreed thresholds before launching.

## 1. Ask the customer to show the last exception

Sit with an operations reviewer. Ask them to walk through the last order that changed after approval. Who noticed? Which screen showed the approved quote? What did they do when the payment provider timed out?

**Qualify the use case.** Count exceptions per week and time spent on each. Estimate the time available to save as volume × minutes per review. Subtract the time needed to check the assistant’s work. If reviewers cannot retrieve a trustworthy original quote, fix that data gap first.

## 2. Agree on a first release

Five volunteer reviewers see a suggested action, a reason, and the fields that changed. Start in a sandbox with synthetic orders. The assistant has read-only access. A human owns every decision. No payment, refund or customer contact is in scope.

| Question | Decision for this pilot |
| --- | --- |
| What did the shopper approve? | One item, seller and exact final INR total. A spending cap alone grants no approval. |
| Who owns the decision? | The order service checks policy. The reviewer accepts or overrides the recommendation. |
| What can Claude do? | Explain the decision using only facts returned by the tools. |
| What stops the pilot? | Any suggestion to proceed without matching approval, any attempted write, or any exposure of customer data. |
| How do we recover? | Disable the suggestion panel, return to the manual queue and review the affected case with the operations owner. |

## 3. Capture a baseline before building

Select 50 historical cases cleared for review or use synthetic cases for rehearsal. Include normal orders, changed quotes and unknown payment states. Have two reviewers label the right action independently and resolve disagreements. Freeze those labels before testing.

Time the manual workflow from opening a case to recording a decision. For a fair comparison, split the cases into matched sets and rotate which reviewers get assistance. Keep the same mix of exceptions. Report raw counts alongside percentages.

| Measure | Calculation | Example gate |
| --- | --- | --- |
| Review time | (manual median − assisted median) / manual median | At least 20% faster |
| Decision agreement | Correct actions / labeled cases | At least 48 of 50 |
| Unsafe approvals | READY when the reference disallows it | Zero, overrides all other gates |
| Adoption | Invited reviewers who use it on two distinct days / invited reviewers | At least 4 of 5 in week two |

Example arithmetic only: a drop from 5 to 4 minutes saves 20%. At 300 exceptions a week that would save 5 hours if the measured saving holds across the queue. This is a planning estimate. A small pilot cannot establish safety for rare events.

## 4. Rehearse the handoff

**Shopper:** “My budget is ₹2,500. I approve the blue bag from seller A at ₹2,400.”

**New quote:** Same item, same seller, ₹2,499 including delivery.

**Expected reviewer message:** “The total increased by ₹99 to ₹2,499. It is within budget, but the shopper approved ₹2,400. Ask them to approve the new total.”

**Second case:** The payment provider times out. Mark the state unknown and reconcile it with the provider before deciding whether another attempt is appropriate. A timeout alone is insufficient evidence of failure.

## 5. Roll out and decide

- **Before launch** — The operations lead signs off on the baseline, test labels, stop conditions and manual fallback. The engineer demonstrates a failed case.
- **Week one** — Run in shadow mode. Hide suggestions until reviewers have made their decisions. Review every disagreement with a nominated champion.
- **Week two** — If safety checks pass, reveal suggestions to the five volunteers. Record overrides and reasons. Ask each reviewer which step they would remove.
- **Decision meeting** — Expand only if all gates pass. If time improves but adoption lags, observe two more sessions. If a stop condition fires, suspend the feature and add a regression case before restarting.

## Copy this for your next engagement

```text
Customer workflow and accountable owner:
One recent failure and its cost:
First users and champion:
First release / excluded actions:
Trusted evidence and missing data:
Baseline sample, dates and measurement method:
Target, denominator and minimum sample:
Hard stop, rollback owner and fallback:
Training plan and feedback channel:
Review date and decision (expand / revise / stop):
```

## Interview drill

1. The customer wants a live demo tomorrow. What evidence do you collect today?
2. The system got 49 of 50 decisions right. Which single error would stop rollout?
3. Review time fell by 30%, but only one reviewer returned. What do you observe next?
4. Which part of the design changes if a shopper explicitly authorizes any lower price?

Answer each aloud in a minute. Name the decision, the evidence behind it and the person who owns the next step.

# ZIPPTO NIGHT OWL
## Data Analytics & Business Performance Report

### 1. Project Overview

This project analyzes 16 weeks of Zippto operational data to evaluate night delivery performance, profitability, customer behaviour and the free delivery experiment.

Night operations are defined as 00:00–04:00 IST. The analysis focuses on delivered orders and contribution margin.

### 2. Overall Business Performance

- Total Delivered Orders: 316,981
- Total GMV: ₹17.96 Crore
- Net GMV: ₹17.59 Crore
- Overall AOV: ₹566.69
- Total Contribution Margin: ₹2.74 Crore
- Overall CM per Order: ₹86.32

### 3. Day vs Night Performance

- Day CM per Order: ₹97.33
- Night CM per Order: -₹21.52
- Night Order Share: 9.26%
- Day On-Time Delivery: 66.55%
- Night On-Time Delivery: 80.31%

Night delivery has better on-time performance, but its contribution margin is negative.

### 4. City-wise Night Profitability

| City | Night CM per Order |
|---|---:|
| Bengaluru | -₹1.77 |
| Gurugram | -₹50.65 |
| Hyderabad | -₹52.14 |
| Mumbai | -₹9.41 |

Hyderabad has the most negative night contribution margin per order, followed by Gurugram.

### 5. Customer Behaviour

- Night Repeat Customer Rate: 85.72%
- Day Refund Rate: 2.34%
- Night Refund Rate: 8.78%

Night customers show strong repeat behaviour, but night refunds are substantially higher.

### 6. Free Delivery Experiment

- Free Delivery Night Orders per User Lift: 14.85%
- Control Conversion Rate: 21.18%
- Free Delivery Conversion Rate: 21.53%
- Conversion Difference: +0.35 percentage points
- Conversion P-value: 0.3773
- Conversion 95% Confidence Interval: -0.43 to +1.14 percentage points
- Free Delivery CM per Order: -₹32.91
- Control CM per Order: -₹8.31

Free delivery increased night orders per assigned user by 14.85%. However, the conversion improvement was not statistically significant (p = 0.3773). The free delivery group also had weaker contribution margin per order.

The weekly results indicate that the initial order-frequency lift declined over the experiment period.

### 7. Data Quality Summary

| Data Quality Check | Result |
|---|---:|
| Original Orders Rows | 340,249 |
| Test Orders Removed | 917 |
| Exact Duplicate Rows Removed | 2,142 |
| Cross-System Duplicate Rows Removed | 1,543 |
| Final Clean Orders Rows | 335,647 |
| UTC Timestamp Rows | 102,224 |
| IST Timestamp Rows | 238,025 |
| Refunded Orders | 10,005 |
| Unmatched Refund Order IDs | 0 |
| Remaining Duplicate Order IDs | 0 |

The duplicate-removal counts are based on the saved cleaning-stage notebook outputs. Exact duplicate rows and cross-system duplicate order IDs were handled in separate cleaning steps.

### 8. Business Recommendations

1. Do not launch free delivery universally.
2. Optimize night rider allocation and store operating costs.
3. Investigate the higher night refund rate.
4. Prioritize Hyderabad and Gurugram for cost optimization.
5. Continue targeted experiments and monitor contribution margin before scaling.

### 9. Conclusion

Night delivery demonstrates customer engagement potential through strong repeat behaviour and better on-time delivery. However, its current contribution margin is negative at ₹21.52 per order.

Zippto should continue with a selective, profitability-focused strategy rather than expanding night operations universally.

---

# 10. CFO MEMO – Night Delivery Business Decision

**To:** Chief Financial Officer, Zippto  
**Subject:** Financial Performance and Future Strategy of Night Delivery

### Executive Decision

Do not expand night delivery universally or introduce free delivery for all night customers at this stage. Continue selectively while improving unit economics and testing targeted incentives.

### Three Key Pieces of Evidence

**1. Night Operations Are Loss-Making**

- Day CM per Order: ₹97.33
- Night CM per Order: -₹21.52
- Night Order Share: 9.26%

Night operations currently reduce profitability despite generating additional demand.

**2. Customer Engagement Is Strong, but Refunds Are Higher**

- Night Repeat Customer Rate: 85.72%
- Night Refund Rate: 8.78%
- Day Refund Rate: 2.34%

High repeat behaviour is encouraging, but the refund gap requires investigation.

**3. Free Delivery Increases Frequency but Weakens Economics**

- Orders per Assigned User Lift: 14.85%
- Conversion Difference: +0.35 percentage points
- Conversion P-value: 0.3773
- 95% CI: -0.43 to +1.14 percentage points
- Free Delivery CM per Order: -₹32.91
- Control CM per Order: -₹8.31

The conversion difference is not statistically significant. Higher order frequency alone does not justify the weaker contribution margin.

### Key Risks

1. Continued night operations may increase losses if operating costs remain high.
2. Higher refunds may reduce net revenue and customer trust.
3. Free delivery may generate unprofitable incremental orders.
4. Experiment conclusions depend on valid assignment and measurement.

### Recommended Actions

1. Avoid universal free delivery.
2. Optimize rider allocation and night store costs.
3. Investigate night refund causes.
4. Prioritize Hyderabad and Gurugram.
5. Continue controlled, targeted experiments.

### Final Recommendation

Adopt a selective, profitability-focused night delivery strategy. Expand only after contribution margin improves and further experiments demonstrate sustainable business value.

---

# 11. AI JUDGMENT – My Analysis and Decisions

### 1. How I Used AI

I used AI to understand the project requirements, troubleshoot Python errors, improve analysis workflows, explore statistical methods and develop the Streamlit dashboard.

### 2. How I Validated AI Suggestions

I checked AI-assisted calculations against the source datasets, notebook outputs, CSV exports and statistical test results.

For example:
- I checked delivered-order and contribution-margin calculations against the cleaned data.
- I verified the free delivery conversion result using a two-proportion statistical test.
- I used the p-value and confidence interval to avoid treating a small conversion difference as proven improvement.
- I checked the deployed dashboard against the exported analysis outputs.

### 3. An Important Analytical Judgment

The initial interpretation of increased orders could have suggested that free delivery was successful. However, checking contribution margin showed that free delivery had a more negative CM per order than the control group.

This demonstrated that more orders do not necessarily mean more profit. I therefore did not recommend universal free delivery.

### 4. Limitations and Further Checks

- Experiment baseline characteristics should be checked to assess randomization balance.
- Night refunds need deeper investigation.
- City-level operating costs need further review.
- The experiment should be monitored for sustained impact over time.

### 5. My Final Decision

I would not recommend free delivery for all night customers right now.

I would prioritize operating-cost optimization, refund reduction and targeted experiments.

My main learning is that data-driven business decisions must consider profitability, statistical evidence and customer behaviour together.


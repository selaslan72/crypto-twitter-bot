# Data API — Agent-paid data service (experimental)

A separate proof-of-concept inside this repository. **Does not modify or depend on the existing Twitter bot.**

## Objective
Validate whether developers or AI-agent operators will pay for fresh, verified, machine-readable data. The x402 payment mechanism is an optional integration experiment, not proof of demand.

## Candidate markets
1. Product price and availability verification
2. Public procurement opportunities and eligibility alerts
3. Supplier comparisons and lead times

## Decision criteria
- Specific buyer and repeated use case
- Data freshness and verifiability
- Legal permission to collect and redistribute
- Existing alternatives and differentiation
- Cost per answer and gross margin
- Willingness to pay demonstrated by an independent buyer

## First milestone
Interview or contact 5 prospective API users and collect 3 concrete sample questions per category. Build a tiny fixture-based API for the highest-scoring use case, then test actual paid usage.

## Safety
No credentials, private customer data, wallet seed phrases, or production payment keys in this public repository. No scraping until source permissions are checked. No automatic spending. All demo results must be labeled as synthetic.

## Status
Planning and local demo only. No live data sources, customers, or payment processing yet.

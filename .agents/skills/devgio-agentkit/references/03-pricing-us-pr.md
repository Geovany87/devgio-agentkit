# Pricing: Puerto Rico and US mainland

Spanish translation: [es/03-pricing-us-pr.md](es/03-pricing-us-pr.md).

Checked 2026-12-09. Confidence tags: V3 = three or more independent sources, V2 = two, V1 = one, EST = estimate derived here. Re-check rates every six months.

## Estimation method
- **Three-point (PERT) per task**, in hours: E = (O + 4M + P) / 6, standard deviation SD = (P - O) / 6. Project range: sum of E plus or minus 2 x sqrt(sum of SD^2) (about 95% if tasks are independent). [V3]
- **COCOMO II** is for large software where size in thousands of source lines can be estimated: PM = 2.94 x Size^E x product of effort multipliers, E = 0.91 + 0.01 x sum of scale factors (Boehm et al., COCOMO II Model Definition Manual, 2000). Use it as a cross-check on big builds, not for small websites. [V3]
- Add 10 to 20% for project management and communication; add contingency for unknowns separately and say so.

## What official wage data says
BLS Occupational Employment and Wage Statistics measure **employee pay**, not freelance billing rates, but they anchor the gap between markets.

| Group (mean hourly, May 2024) | San Juan metro | US | Source |
|---|---|---|---|
| All occupations | $17.98 | $32.66 | [BLS San Juan](https://www.bls.gov/regions/northeast/news-release/occupationalemploymentandwages_sanjuan.htm) [V1 official] |
| Computer and mathematical | $24.58 | $56.16 | same [V1 official] |
| Arts, design, entertainment, media | $21.14 | $37.04 | same [V1 official] |

Puerto Rico employee pay in these groups is roughly 45 to 55% of the US level. Look up a specific occupation and metro (for example Philadelphia) at [data.bls.gov/oes](https://data.bls.gov/oes/).

## Market price ranges (US, 2026)
Mostly from vendor and agency surveys, which have a sales motive. Use as rough ranges and label them "typical US market, 2026".

| Work | Freelancer | Studio or agency | Confidence |
|---|---|---|---|
| Logo only | $300 to $2,500 | $2,000 to $10,000+ | V3 freelance, V2 agency |
| Brand identity (logo, colors, type, guidelines) | $1,000 to $6,000 | $4,000 to $20,000+ | V2 |
| Small-business website, 5 to 10 pages | $1,500 to $5,000 | $5,000 to $15,000+ | V3 freelance, V2 agency |
| Website care plan | $80 to $300 per month | | V1 |
| Managed IT support | $100 to $250 per user per month (wider $50 to $300) | | V3 (one conflicting source higher) |
| Hourly, web development | $20 to $150+ | $80 to $200+ | V1 |
| Hourly, graphic design | $25 to $150 | $100 to $300+ | V1 |

## Rate tiers to quote (owner sets the final numbers)
No published source gives Puerto Rico freelance billing rates. These tiers are **EST**: the US mid-market range scaled by the BLS wage ratio, rounded. Replace them with the owner's real rates.

| Tier | Puerto Rico local | US mainland (incl. Philadelphia) |
|---|---|---|
| Junior or simple production work | $30 to $50/h | $50 to $85/h |
| Standard professional work | $50 to $85/h | $85 to $135/h |
| Senior, specialist, rush | $85 to $125/h | $135 to $200/h |

## Quote structure
1. Scope: deliverables, exclusions, assumptions, client responsibilities, number of revision rounds.
2. Estimate table per task (O, M, P, E, SD).
3. Three options:
   - **Essential:** the minimum that solves the problem.
   - **Recommended:** what you would do for your own business.
   - **Comprehensive:** adds growth items (SEO setup, care plan, extra assets).
4. Pass-through costs listed separately with who pays and whether they recur: domain, hosting, email, SaaS seats, stock assets, fonts, printing.
5. Payment: 50% to start, 30% at a midpoint milestone, 20% on delivery, unless the owner sets otherwise. IP transfers on final payment (see reference 02).
6. Validity date (for example 30 days) and the rate tier used.

## Taxes (flag, do not compute as legal fact)
Not legal advice; review with a licensed attorney or CPA in PR/US.
- Puerto Rico IVU: general rate 11.5%; business-to-business and designated professional services at a reduced 4% [V3 for 4%]. Which services qualify needs a Hacienda check.
- Pennsylvania: 6% state sales tax; many professional services are not taxable, and some digital products are. Check PA Department of Revenue and Philadelphia rules for the specific service.

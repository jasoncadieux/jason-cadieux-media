"""Sample batch: 10 posts built from verified facts + Wallet Math."""
import json
from wallet import monthly_pi, total_interest, pct_of

# ---- Verified facts (value, period, source URL) ----
RATE_NOW = 7.21        # Freddie Mac PMMS, week of 2026-11-25
RATE_PRIOR = 7.28      # prior week
RATE_YEAR_AGO = 6.23   # year ago
MEDIAN_PRICE = 416_700  # NAR, Oct 2026
SALES_SAAR = 3.75      # NAR, Oct 2026, millions
RENT = 1_692           # Realtor.com Oct 2026 Rent Report
COLA_AVG = 75          # SSA, avg retiree, Jan 2027
PARTB_UP = 6.50        # CMS, 2027 Part B standard premium increase
PARTB_2027 = 209.40
GAS_YOY = 37.4         # BLS CPI Oct 2026, Table A, NSA 12-mo
LIMIT_401K = 25_500    # IRS IR-2026-136
JOBS = 165_000         # BLS, Oct 2026 (p)
UNEMP = 4.1
AHE_UP = 0.14

SRC = {
    "pmms": "https://www.freddiemac.com/pmms",
    "nar": "https://www.nar.realtor/newsroom/existing-home-sales-decreased-5-5-percent-october-nar-report",
    "rent": "https://www.realtor.com/research/",
    "ssa": "https://www.ssa.gov/news/en/mip/2026-10-01-f.html",
    "cms": "https://public-inspection.federalregister.gov/2026-23601.pdf",
    "cpi": "https://www.bls.gov/news.release/cpi.nr0.htm",
    "irs": "https://www.irs.gov/node/167581",
    "bls": "https://www.bls.gov/cpi/",
}

def mortgage_note(principal, rate, term=30, desc=""):
    return (f"Illustrative US${principal:,.0f} loan{desc}, {term}-year fixed at {rate:.2f}%, principal and interest only. "
            "Excludes property taxes, insurance, PMI, HOA fees and closing costs. Not a lender quote.")


def money(x, cents=False):
    from decimal import Decimal, ROUND_HALF_UP
    q = Decimal("0.01") if cents else Decimal("1")
    d = Decimal(str(round(x, 6))).quantize(q, rounding=ROUND_HALF_UP)
    return f"${d:,.2f}" if cents else f"${d:,.0f}"


p_now = monthly_pi(400_000, RATE_NOW)
p_ya = monthly_pi(400_000, RATE_YEAR_AGO)
loan_med = MEDIAN_PRICE * 0.9
p_med = monthly_pi(loan_med, RATE_NOW)
p_med_half = monthly_pi(loan_med, RATE_NOW - 0.5)
p_low1 = monthly_pi(400_000, RATE_NOW - 1)
int_diff = total_interest(400_000, RATE_NOW) - total_interest(400_000, RATE_NOW - 1)
q_point = monthly_pi(400_000, RATE_NOW) - monthly_pi(400_000, RATE_NOW - 0.25)
gas_new = 200 * (1 + GAS_YOY / 100)
cola_net = COLA_AVG - PARTB_UP

posts = [
    dict(id="P01", tag="HOUSING",
         headline="Mortgage rates dipped this week, still nearly a point above last year",
         big=f"{RATE_NOW}%", label="Average 30-year fixed, week of Nov 25, 2026",
         bars=[(f"A year ago ({RATE_YEAR_AGO}%)", p_ya), (f"Now ({RATE_NOW}%)", p_now)],
         meaning=f"About {money(p_now - p_ya)} more per month, or {money((p_now - p_ya) * 12)} a year, than at last year's rate.",
         note=mortgage_note(400_000, RATE_NOW) + f" Comparison: same loan at {RATE_YEAR_AGO}%.",
         source="Source: Freddie Mac PMMS, Nov 25, 2026",
         caption=(f"Freddie Mac's weekly average for a 30-year fixed mortgage eased to {RATE_NOW}% (week of Nov 25), "
                  f"down from {RATE_PRIOR}% the week before. A year ago it was {RATE_YEAR_AGO}%. On a $400,000 loan, "
                  f"that's about {money(p_now)}/month in principal and interest vs. about {money(p_ya)} at last year's rate: "
                  f"roughly {money(p_now - p_ya)} more each month. Already have a fixed-rate loan? Your payment doesn't change.\n\n"
                  "Source: Freddie Mac PMMS, Nov 25, 2026."),
         first_comment=f"Source: {SRC['pmms']}", question=False),
    dict(id="P02", tag="HOUSING",
         headline="Home sales just hit their slowest pace since 2010",
         big=f"{SALES_SAAR}M", label="Existing-home sales, Oct 2026 (annual pace)",
         chips=["-5.5% vs. September", "-8.8% vs. a year ago"],
         meaning=(f"Prices didn't drop: median {money(MEDIAN_PRICE)} (+0.4% in a year). With 10% down at {RATE_NOW}%, "
                  f"that's about {money(p_med)}/month."),
         note=mortgage_note(loan_med, RATE_NOW, desc=" (10% down on the median price)"),
         source="Sources: NAR, Oct 2026; Freddie Mac PMMS, Nov 25, 2026",
         caption=(f"Sales of previously owned homes fell 5.5% in October to a {SALES_SAAR} million annual pace, the slowest since 2010 "
                  f"in NAR's data. Yet the median price still rose 0.4% from a year earlier to {money(MEDIAN_PRICE)}, the 40th straight "
                  f"annual gain. Fewer sales, no price relief: with 10% down at this week's {RATE_NOW}% average rate, the median home "
                  f"works out to about {money(p_med)}/month in principal and interest.\n\n"
                  "Sellers holding out or buyers waiting: what are you seeing where you live?\n\nSource: NAR, Oct 2026."),
         first_comment=f"Source: {SRC['nar']}", question=True),
    dict(id="P03", tag="HOUSING",
         headline="Rents rose year over year for the first time since mid-2023",
         big=money(RENT), label="Median asking rent, 50 largest metros, Oct 2026",
         chips=["+$1 vs. a year ago", "Studio to 2-bedroom"],
         meaning=f"A small rise, but a turn after 3+ years of declines. A year of rent at this level: {money(RENT * 12)}.",
         note="", source="Source: Realtor.com October 2026 Rent Report",
         caption=(f"The median asking rent for studio to two-bedroom units in the 50 largest US metros rose $1 from a year earlier "
                  f"to {money(RENT)} in October, per Realtor.com: the first annual increase since June 2023. Tiny, but it's a turn. "
                  f"Realtor.com links it to a 26% drop in new apartment completions in the third quarter. At {money(RENT)}, "
                  f"a year of rent is about {money(RENT * 12)}.\n\nSource: Realtor.com, Oct 2026 Rent Report."),
         first_comment=f"Source: {SRC['rent']}", question=False),
    dict(id="P04", tag="HOUSING",
         headline="First-time buyers are getting squeezed out",
         big="29%", label="Share of October home sales to first-time buyers",
         chips=["32% a year ago", "About 40% historically"],
         meaning=(f"Down payment on the {money(MEDIAN_PRICE)} median home: 3.5% = {money(pct_of(MEDIAN_PRICE, 3.5))}, "
                  f"10% = {money(pct_of(MEDIAN_PRICE, 10))}, 20% = {money(pct_of(MEDIAN_PRICE, 20))}."),
         note="Before closing costs.", source="Source: NAR, October 2026 Existing-Home Sales",
         caption=("First-time buyers made up 29% of existing-home sales in October, down from 31% in September and 32% a year "
                  "earlier, per NAR. Historically they've been about 40%. The math explains part of it: on the "
                  f"{money(MEDIAN_PRICE)} median home, 10% down is {money(pct_of(MEDIAN_PRICE, 10))} and 20% is "
                  f"{money(pct_of(MEDIAN_PRICE, 20))}, before closing costs. Even 3.5% down is "
                  f"{money(pct_of(MEDIAN_PRICE, 3.5))}.\n\nSource: NAR, Oct 2026."),
         first_comment=f"Source: {SRC['nar']}", question=False),
    dict(id="P05", tag="MONEY",
         headline="Your 2027 Social Security raise, after Medicare takes its cut",
         big=f"+{money(cola_net, True)}", label="Approx. average monthly gain after the Part B increase",
         bars=[("3.6% COLA, average retiree", COLA_AVG, "+"), ("Medicare Part B increase", PARTB_UP, "-")],
         bar_fmt="money_plain",
         meaning=f"About {money(cola_net * 12)} more a year for a typical retiree paying standard Part B from their check.",
         note="Higher-income retirees pay more for Part B.",
         source="Sources: SSA, Oct 14, 2026; CMS, Nov 17, 2026",
         caption=(f"Social Security benefits rise 3.6% in January 2027, about ${COLA_AVG} a month for the average retiree, per the SSA. "
                  f"But the standard Medicare Part B premium also rises ${PARTB_UP:.2f}, to ${PARTB_2027:.2f} a month (CMS). For a typical "
                  f"retiree who pays Part B from their check, that leaves roughly {money(cola_net, True)} more per month, or about "
                  f"{money(cola_net * 12)} a year. Higher earners pay more for Part B.\n\n"
                  "How far will your raise actually go this year?\n\nSources: SSA, CMS."),
         first_comment=f"Sources: {SRC['ssa']} | {SRC['cms']}", question=True),
    dict(id="P06", tag="MONEY",
         headline="Gas costs 37% more than a year ago",
         big=f"+{GAS_YOY}%", label="Gasoline prices, Oct 2026 vs. Oct 2025",
         chips=["All prices +0.4% in October", "+0.6% in September"],
         meaning=(f"If you spent $200/month on gas last fall, the same driving now costs about {money(gas_new)}: "
                  f"roughly {money((gas_new - 200) * 12)} more a year."),
         note="Hypothetical household. Not seasonally adjusted.", source="Source: BLS, October 2026 CPI",
         caption=(f"Gasoline prices were up {GAS_YOY}% in October from a year earlier, according to the Bureau of Labor Statistics. "
                  "Overall consumer prices rose 0.4% for the month after 0.6% in September. There's no full annual inflation rate "
                  "this time because BLS couldn't collect October 2025 data during last year's shutdown. If you spent $200/month on "
                  f"gas a year ago, the same driving now costs about {money(gas_new)}: roughly {money((gas_new - 200) * 12)} more a year."
                  "\n\nSource: BLS CPI, Oct 2026."),
         first_comment=f"Source: {SRC['cpi']}", question=False),
    dict(id="P07", tag="MONEY",
         headline="You can save $1,000 more in your 401(k) next year",
         big=money(LIMIT_401K), label="2027 401(k) contribution limit (was $24,500)",
         chips=["Age 50+: $34,000", "Ages 60-63: $37,250", "IRA: stays $7,500"],
         meaning=f"To max it out: about {money(LIMIT_401K / 12)} a month, or {money(LIMIT_401K / 26, True)} per paycheck if paid every two weeks.",
         note="", source="Source: IRS, IR-2026-136, Nov 12, 2026",
         caption=(f"The IRS raised the 2027 401(k) employee contribution limit to {money(LIMIT_401K)}, up $1,000. Workers 50 and older "
                  "can add $8,500 in catch-up contributions ($34,000 total), and ages 60-63 get a higher $11,750 catch-up "
                  "($37,250 total). The IRA limit stays at $7,500. Maxing a 401(k) in 2027 means about "
                  f"{money(LIMIT_401K / 12)} a month, or {money(LIMIT_401K / 26, True)} per paycheck if you're paid every two weeks."
                  "\n\nSource: IRS, Nov 12, 2026."),
         first_comment=f"Source: {SRC['irs']}", question=False),
    dict(id="P08", tag="MONEY",
         headline="Employers added 165,000 jobs in October",
         big="165K", label="Payroll jobs added, Oct 2026 (preliminary)",
         chips=[f"Unemployment: {UNEMP}%", f"Avg. hourly pay: +${AHE_UP:.2f}"],
         meaning=f"A 14-cent raise is about {money(AHE_UP * 40 * 52)} more a year for someone working 40 hours a week, before taxes.",
         note="", source="Source: BLS Employment Situation, Oct 2026",
         caption=(f"US employers added {JOBS:,} jobs in October (preliminary), per the Bureau of Labor Statistics, and the "
                  f"unemployment rate was {UNEMP}%. Average hourly earnings rose 14 cents for the month. For a full-time worker at "
                  f"40 hours a week, 14 cents an hour is about {money(AHE_UP * 40 * 52)} more a year, before taxes."
                  "\n\nSource: BLS, October 2026 Employment Situation."),
         first_comment=f"Source: {SRC['bls']}", question=False),
    dict(id="P09", tag="EXPLAINER",
         headline="What one percentage point on a mortgage really costs",
         big=money(int_diff), label=f"Extra interest over 30 years on $400K: {RATE_NOW}% vs. {RATE_NOW - 1:.2f}%",
         bars=[(f"At {RATE_NOW - 1:.2f}%", p_low1), (f"At {RATE_NOW}%", p_now)],
         meaning=f"One point = about {money(p_now - p_low1)} more every month. Even a quarter point is about {money(q_point)}/month.",
         note=mortgage_note(400_000, RATE_NOW) + f" Compared with {RATE_NOW - 1:.2f}%.",
         source="Calculation: Jason Cadieux; rate: Freddie Mac PMMS, Nov 25, 2026",
         caption=(f"One percentage point sounds small. On a $400,000, 30-year loan it isn't: at {RATE_NOW}% (this week's average) "
                  f"principal and interest is about {money(p_now)}/month; at {RATE_NOW - 1:.2f}% it's about {money(p_low1)}. "
                  f"That's {money(p_now - p_low1)} a month and about {money(int_diff)} in extra interest over the life of the loan. "
                  f"Even a quarter point is roughly {money(q_point)} a month, which is why comparing several rate quotes can pay off."
                  "\n\nRate source: Freddie Mac PMMS, Nov 25, 2026."),
         first_comment=f"Rate source: {SRC['pmms']}", question=False),
    dict(id="P10", tag="YOUR TAKE",
         headline="Rates near 7.2%, sales at a 16-year low. Buy now or wait?",
         big=f"{RATE_NOW}%", label="Average 30-year fixed, week of Nov 25, 2026",
         chips=[f"Median home: {money(MEDIAN_PRICE)}", "Sales: slowest since 2010"],
         meaning=(f"On the median home with 10% down, a half-point drop in rates would cut principal and interest by about "
                  f"{money(p_med - p_med_half)}/month."),
         note=mortgage_note(loan_med, RATE_NOW, desc=" (10% down on the median price)") + f" Compared with {RATE_NOW - 0.5:.2f}%.",
         source="Sources: Freddie Mac PMMS, Nov 25, 2026; NAR, Oct 2026",
         caption=(f"Rates eased slightly this week to {RATE_NOW}%, home sales are at their slowest pace since 2010, and the median "
                  f"price is still {money(MEDIAN_PRICE)}. On the median home with 10% down, a half-point drop in rates would lower "
                  f"principal and interest by about {money(p_med - p_med_half)} a month.\n\n"
                  "Would you buy at today's rates, or wait? What's driving your decision?\n\nSources: Freddie Mac, NAR."),
         first_comment=f"Sources: {SRC['pmms']} | {SRC['nar']}", question=True),
]

for p in posts:
    words = len(p["caption"].replace("\n", " ").split())
    p["caption_words"] = words

with open("../samples/posts.json", "w") as f:
    json.dump(posts, f, indent=1, default=str)
for p in posts:
    print(p["id"], p["caption_words"], "words |", p["meaning"])
print("questions:", sum(p["question"] for p in posts), "/", len(posts))

# Electric Two-Wheeler Market Entry Study

**Which Indian states should an electric two-wheeler (e-2W) maker enter first?** This study ranks the 12 largest e-2W states using public government data:

- registrations from the VAHAN dashboard
- public charging stations from a PIB release
- population projections from MoHFW
- state EV policies

It then recommends the first three states, an entry sequence and a rough market size.

Author: Nishant Goel (BITS Pilani) · Dec 2026 · Report: [`report/EV_Market_Entry_Study.pdf`](report/EV_Market_Entry_Study.pdf) · Notebook: [`notebooks/ev_2w_market_entry.ipynb`](notebooks/ev_2w_market_entry.ipynb)

---

## Recommendation in one paragraph

Enter **Karnataka first, then Tamil Nadu, then Maharashtra**.

- **Karnataka** is the most attractive state under all five weightings tested (base score 68/100). It has 2.57 lakh e-2W registrations in 2026 so far, the second-highest EV share of two-wheeler sales (16.4%), the densest public charging network (8.9 stations per lakh people) and a market where no maker holds more than 27%.
- **Tamil Nadu** is in the top 3 under 4 of 5 weightings. It is the least concentrated large market (HHI 1,436), grew 72% in 2026 year to date, and its road-tax waiver is extended to Dec 2027.
- **Maharashtra** is the largest market (3.13 lakh units, 14.8% of India) and has the strongest policy, but it is the most concentrated (Bajaj 40%, HHI 2,310). It goes third, once the product and service network are proven.

Together the three states registered **8.0 lakh e-2Ws in 2026 YTD**, about **₹9,650 crore at an assumed ₹1.2 lakh average price**. A 3% share by year 3 would mean about 24,000 units, or ₹290 crore of revenue a year.

## Key findings

| | Number | Source |
|---|---|---|
| India e-2W registrations, 2026 (1 Jan - 15 Dec) | **21.1 lakh**, 9.0% of all 2W registrations (2025: 13.4 lakh, 6.4%) | VAHAN |
| Growth, 2025 → 2026 YTD | **+57%** nationally (11.5 months vs 12) | VAHAN |
| Share of the 12 states studied | 88.2% of India's 2026 YTD e-2W registrations | VAHAN |
| Largest state markets, 2026 YTD | Maharashtra 3.13 lakh, Karnataka 2.57 lakh, Tamil Nadu 2.34 lakh | VAHAN |
| Fastest growing, CAGR 2022-25 | Uttar Pradesh 70%, Madhya Pradesh 64%, Odisha 38% | VAHAN |
| Highest EV penetration, 2026 YTD | Odisha 16.9%, Karnataka 16.4%, Kerala 16.2% | VAHAN |
| Big four makers' share of the 12 states (2025) | TVS 23.5%, Bajaj 21.1%, Ather 16.9%, Ola 14.2% | VAHAN |
| Least / most concentrated market (HHI) | Delhi 968 / Maharashtra 2,310 | VAHAN, computed |
| Public charging stations per lakh people | Karnataka 8.9, Delhi 8.8 … Uttar Pradesh 1.0 (India 2.1) | PIB + MoHFW |

![National trend](charts/01_national_trend.png)

## Method

**1. Scope.** The 12 largest e-2W states by 2025 registrations: Maharashtra, Karnataka, Tamil Nadu, Uttar Pradesh, Madhya Pradesh, Kerala, Rajasthan, Odisha, Telangana, Gujarat, Andhra Pradesh and Delhi. Together they account for 87.4% of 2025 volume. The next state, Chhattisgarh, had 31,009 units.

**2. Metrics.**

| Lens | Metric | Base weight |
|---|---|---|
| Size | e-2W registrations, 2026 YTD | 25% |
| Growth | e-2W CAGR 2022 → 2025 (full years; 2021 excluded as a Covid-hit, tiny base) | 20% |
| Adoption | e-2W share of all 2W registrations, 2026 YTD | 10% |
| Competition | HHI of 2025 maker shares (lower = more open; scale flipped) | 15% |
| Charging | Public charging stations per lakh people | 15% |
| Policy | 0-3: road-tax waiver (2 = full, 1 = partial or lapsed in 2026) + 1 for a purchase/SGST incentive | 15% |

Each metric is min-max scaled to 0-100 across the 12 states. The score is the weighted sum.

**3. Sensitivity.** The ranking was recomputed under four other weightings. Karnataka is #1 in all five.

| Scenario | Size | Growth | Adoption | Competition | Charging | Policy | Top 3 |
|---|---|---|---|---|---|---|---|
| Base case | 25 | 20 | 10 | 15 | 15 | 15 | Karnataka, Maharashtra, Tamil Nadu |
| Demand-led | 40 | 25 | 10 | 10 | 10 | 5 | Karnataka, Maharashtra, Tamil Nadu |
| Policy-neutral | 30 | 25 | 10 | 20 | 15 | 0 | Karnataka, Tamil Nadu, Maharashtra |
| Entrant-friendly | 20 | 15 | 10 | 25 | 20 | 10 | Karnataka, Delhi, Tamil Nadu |
| Equal weights | 16.7 | 16.7 | 16.7 | 16.7 | 16.7 | 16.7 | Karnataka, Delhi, Odisha |

Times in the top 3: Karnataka 5/5, Tamil Nadu 4/5, Maharashtra 3/5, Delhi 2/5, Odisha 1/5.

![Scores](charts/06_score_components.png)
![Sensitivity](charts/07_sensitivity_ranks.png)

## Findings by lens

**Demand.** Maharashtra, Karnataka and Tamil Nadu are the three largest markets, at 38% of India's 2026 YTD volume. Uttar Pradesh and Madhya Pradesh grew fastest from 2022 to 2025 (70% and 64% a year), but from low adoption: UP's EV share is only 5.4% in India's largest two-wheeler market (32.9 lakh 2W registrations in 2026 YTD). Gujarat shrank (−3% a year, 2022-25) and Delhi was flat (+2%), though both grew strongly in 2026.

![Size and growth](charts/02_state_size_growth.png)
![Penetration vs growth](charts/03_penetration_vs_growth.png)

**Competition.** Four makers (TVS, Bajaj, Ather, Ola) hold three-quarters of the 12-state market, but leadership differs by state:

- Ather leads Karnataka (27%) and Kerala (29%).
- Bajaj leads Maharashtra (40%) and Gujarat (26%).
- TVS leads most other states.

Delhi (HHI 968) and Tamil Nadu (1,436) are the most open markets. Maharashtra (2,310) and Madhya Pradesh (2,033) are the hardest to break into.

![Maker share](charts/04_maker_share.png)

**Charging.** Karnataka (6,097 stations) and Delhi (1,967) are far ahead on density, at about 8.9 per lakh people. Uttar Pradesh, Madhya Pradesh and Odisha have about 1 per lakh. Most e-2W owners charge at home, so this lens carries only 15% weight.

![Charging](charts/05_charging.png)

**Policy (2026).**

| State | Score | Road-tax / purchase incentive | Evidence |
|---|---|---|---|
| Maharashtra | 3 | 100% MV-tax exemption, EV Policy 2025-30; purchase incentive | secondary |
| Odisha | 3 | Road-tax and registration waiver; purchase incentive; policy extended to 31 Dec 2026 | official + secondary |
| Rajasthan | 3 | Reported 100% road-tax exemption (low confidence); SGST reimbursement | secondary |
| Andhra Pradesh | 3 | 100% road-tax exemption under EV Policy 4.0 (2024-29); reported 5% subsidy | secondary |
| Delhi | 3 | EV Policy 2026 (Jul 2026-Mar 2030), ₹10,000/kWh up to ₹30,000 for e-2W | secondary |
| Karnataka | 2 | e-2W stay road-tax exempt after the 2026 amendment; no purchase subsidy | secondary |
| Tamil Nadu | 2 | 100% road-tax waiver extended to 31 Dec 2027 | secondary |
| Telangana | 2 | 100% road-tax and registration exemption (G.O.Ms.No.12, 2021; extended to Dec 2026) | official + secondary |
| Uttar Pradesh | 1 | 3-year waiver and subsidy lapsed Oct 2025 | secondary |
| Madhya Pradesh | 1 | Exemption only in the policy's first year (EV Policy 2025, s.11.1) | official |
| Kerala | 1 | Reduced lifetime tax (5%, cut to 3%), not an exemption | secondary |
| Gujarat | 1 | 1% EV road tax lapsed Mar 2026 | secondary |

Full notes and every source link are in [`data/raw/state_ev_policy_2w_dec2026.csv`](data/raw/state_ev_policy_2w_dec2026.csv).

## Recommendation and entry plan

| Phase | When | State | Why | Watch-outs |
|---|---|---|---|---|
| 1 | Months 0-12 | **Karnataka** (Bengaluru first) | #1 under every weighting; 16.4% EV penetration means buyers already accept e-2Ws; densest chargers; leader holds only 27% | Ather's home market (27%), TVS 22%: compete on price or a niche, not head-on |
| 2 | Months 9-18 | **Tamil Nadu** | Least concentrated large market (HHI 1,436); +72% in 2026 YTD; road-tax waiver to Dec 2027; next door, so the service and parts network can be shared | Weak public charging (2.3 per lakh): bundle home chargers or partner on swapping |
| 3 | Months 18-30 | **Maharashtra** | Largest market (3.13 lakh units) and strongest policy (score 3/3, to 2030) | Most concentrated (Bajaj 40%, HHI 2,310): needs a proven product and dealer network first |
| Watchlist | Review yearly | Delhi, Odisha, Uttar Pradesh | Delhi: most fragmented and new subsidy, but small (66k). Odisha: highest penetration (16.9%) and +100% in 2026, but policy expires 31 Dec 2026. UP: fastest growth and largest 2W base, but 5.4% penetration, sparse chargers and incentives lapsed | |

**Market sizing (rough; assumptions in bold).**

Logic: units × average selling price, and units × entrant share × ASP. The volume is the 2026 YTD actual (1 Jan - 15 Dec), **held flat** (no growth assumed). The **ASP is ₹1.2 lakh (range ₹1.0-1.4 lakh)**. The **entrant share is 1% in year 1 and 3% in year 3**. These three are assumptions, not data.

| | e-2W units 2026 YTD | Market value (₹ crore, base ASP) | Range (₹ crore) | Year-1 units at 1% | Year-3 units at 3% | Year-3 revenue (₹ crore) |
|---|---|---|---|---|---|---|
| Karnataka | 256,607 | 3,079 | 2,566 - 3,592 | 2,566 | 7,698 | 92 |
| Tamil Nadu | 234,487 | 2,814 | 2,345 - 3,283 | 2,345 | 7,035 | 84 |
| Maharashtra | 313,152 | 3,758 | 3,132 - 4,384 | 3,132 | 9,395 | 113 |
| **Top 3 combined** | **804,246** | **9,651** | 8,042 - 11,259 | 8,042 | 24,127 | **290** |
| All 12 states | 1,861,398 | 22,337 | 18,614 - 26,060 | 18,614 | 55,842 | 670 |

For scale, Greaves, the 6th-largest maker, held 3.9% of the 12 states' 2025 volume. A 3% share in year 3 is ambitious but not out of line.

**Key risks.**

1. **Incumbent response.** TVS, Bajaj, Ather and Ola together hold about 76%. Price cuts by them would squeeze an entrant's margin.
2. **Policy reversal.** UP's and Gujarat's waivers lapsed and Karnataka ended car exemptions in 2026. Incentives can disappear mid-plan.
3. **Policy-data quality.** Several scores rest on press reports, not the notification itself. The policy-neutral scenario still puts Karnataka, Tamil Nadu and Maharashtra in the top 3, so the recommendation does not depend on them.
4. **Charging gaps outside Karnataka.** Tamil Nadu has 4.3 public stations per 1,000 e-2Ws, against Karnataka's 10.6.

## Data sources (all accessed 15 Dec 2026)

| Data | Source | How obtained |
|---|---|---|
| 2W and e-2W registrations by state, 2021-2025 and 2026 YTD | VAHAN4 dashboard, MoRTH: https://vahan.parivahan.gov.in/vahan4dashboard/vahan/view/reportview.xhtml | Read from the dashboard tables (see below); transcribed to `data/raw/vahan_*.psv` |
| e-2W registrations by maker, 12 states, 2025 | Same dashboard, Y-axis = Maker | As above; each state's maker table sums exactly to its e-2W total |
| Public EV charging stations by state (29,277 total) | PIB, Ministry of Heavy Industries, Rajya Sabha reply, 1 Aug 2025 (data from Ministry of Power): https://www.pib.gov.in/PressReleasePage.aspx?PRID=2151390 | Copied from the release table to `data/raw/pib_public_evcs_by_state_aug2025.csv` |
| Projected population, 1 July 2025 | MoHFW / National Commission on Population, *Population Projections for India and States 2011-2036*, Table 11: https://nhm.gov.in/New_Updates_2018/Report_Population_Projection_2019.pdf | PDF downloaded; table transcribed |
| State EV policy (2W) | Official documents where found (MP EV Policy 2025; Telangana G.O.Ms.No.12; Odisha EV Policy 2021; AP G.O.MS.No.74 via BEE), plus news reports for later amendments. Every URL is in the CSV | Read and scored by hand; evidence level recorded |

Raw PDFs are **not committed** (licence unclear). Run `scripts/fetch_sources.sh` to re-download them into `data/raw/downloads/`.

### Reproducing the VAHAN tables

VAHAN has no API, and its "Download EXCEL" button needs a session. The tables were read from the page.

1. Open the report view linked above. Set Type = Actual Value, State = All, Y-axis = **State**, X-axis = **Calendar Year**, Year Type = Calendar Year, Year = 2021-2025 (max 5 at once). Click **Refresh**.
2. Expand the left filter panel (arrow at the left edge). Under *Vehicle Category* tick TWO WHEELER (Invalid Carriage), TWO WHEELER(NT) and TWO WHEELER(T). Click the panel's **Refresh**. This gives all 2W.
3. Additionally tick *Fuel* = **ELECTRIC(BOV)** and **PURE EV** and click the panel's Refresh. This gives e-2W.
4. Makers: set Y-axis = **Maker**, X-axis = Calendar Year, Year = 2025, pick a single State, and repeat steps 2-3.
5. 2026 YTD: Y-axis = State, X-axis = **Vehicle Category Group**, Year = 2026. Choose TWO WHEELER in the table's group drop-down and read the TOTAL column. Then add the two fuel filters as in step 3.

Note: the dashboard says it will be replaced by https://analytics.parivahan.gov.in/analytics. It was still working on 15 Dec 2026.

## Limitations

- **2026 is year to date** (to 15 Dec). Maker shares are for calendar 2025.
- **Charging** counts all public stations as of Aug 2025, most of them built for cars. Home charging, which most e-2W owners use, is not captured.
- **HHI** leaves out makers with fewer than 100 units in a state, so it is a slight lower bound.
- **e-2W fleet** (for chargers per 1,000 e-2Ws) = 2021-2025 registrations. It ignores older vehicles and scrapping.
- **Policy scores** are a coarse rubric. Many rest on secondary sources (flagged per state).
- **Price and share** assumptions in the sizing are illustrative, not estimated from data.

## Repository

```
data/raw/          transcribed source tables (VAHAN, PIB, population, policy)
data/processed/    metrics, scores, ranks, sizing (written by the notebook)
notebooks/         ev_2w_market_entry.ipynb (the analysis)
charts/            PNG charts (written by the notebook)
report/            EV_Market_Entry_Study.pdf and its HTML source
scripts/           build_notebook.py (notebook source), fetch_sources.sh, build_report.sh
```

Rerun:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace notebooks/ev_2w_market_entry.ipynb
```

"""Builds notebooks/ev_2w_market_entry.ipynb from the cell sources below.

Run from the repo root:
    python scripts/build_notebook.py
    jupyter nbconvert --to notebook --execute --inplace notebooks/ev_2w_market_entry.ipynb
"""
from pathlib import Path
import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
cells = []
md = lambda s: cells.append(nbf.v4.new_markdown_cell(s.strip()))
code = lambda s: cells.append(nbf.v4.new_code_cell(s.strip()))

md(r"""
# Electric Two-Wheeler (e-2W) Market Entry Study: which Indian states to enter first

**Client question (hypothetical):** an electric two-wheeler maker wants to launch outside its home market. Which 3 states should it enter first, and in what order?

**Approach:** compare the 12 largest e-2W states on five lenses: demand size, demand growth, EV adoption (penetration), competition, charging infrastructure and state policy. Combine them in a transparent weighted score, then check how robust the ranking is to the weights.

**Data (all public; details and URLs in `README.md`, accessed 15 Dec 2026):**

| File in `data/raw/` | Source | What it holds |
|---|---|---|
| `vahan_2w_total_by_state_year.psv` | VAHAN4 dashboard (MoRTH) | All two-wheeler registrations by state, calendar years 2021-2025 |
| `vahan_e2w_by_state_year.psv` | VAHAN4 dashboard, fuel = ELECTRIC(BOV) + PURE EV | Electric two-wheeler registrations by state, 2021-2025 |
| `vahan_2w_total_2026_ytd.psv`, `vahan_e2w_2026_ytd.psv` | VAHAN4 dashboard | Same, for 1 Jan - 15 Dec 2026 (year to date) |
| `vahan_e2w_maker_2025.psv` | VAHAN4 dashboard, Y-axis = Maker | e-2W registrations by maker, 12 states, 2025 |
| `pib_public_evcs_by_state_aug2025.csv` | PIB release PRID 2151390 (Ministry of Heavy Industries, 1 Aug 2025) | Public EV charging stations by state |
| `population_projection_1jul2025_thousands.csv` | MoHFW / National Commission on Population, *Population Projections for India and States 2011-2036*, Table 11 | Projected population, 1 July 2025 |
| `state_ev_policy_2w_dec2026.csv` | State EV policy documents and news reports (one row per state, sources listed) | e-2W road-tax and purchase incentives in force in 2026 |
""")

code(r"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

ROOT = Path.cwd().parent if Path.cwd().name == "notebooks" else Path.cwd()
RAW, OUT, CHARTS = ROOT / "data/raw", ROOT / "data/processed", ROOT / "charts"
OUT.mkdir(parents=True, exist_ok=True); CHARTS.mkdir(exist_ok=True)
pd.set_option("display.width", 160, "display.max_columns", 30)

# Chart style: one hue for single-series charts, fixed categorical order, quiet axes.
INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
BLUE = "#257de0"
CAT = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17"]  # validated, adjacent-pair CVD safe
OTHER = "#c9c9c9"
SEQ = LinearSegmentedColormap.from_list("seq_blue", ["#cce3fd", "#84b9f3", "#338ced", "#1b64be", "#0e3d7e"])
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 10, "text.color": INK, "axes.labelcolor": INK2, "axes.edgecolor": AXIS,
    "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 12, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "figure.dpi": 110, "savefig.dpi": 200, "savefig.bbox": "tight",
})

def save(fig, name):
    fig.savefig(CHARTS / name, facecolor="white")
    plt.show()

def note(ax, text):
    ax.figure.text(0.01, -0.01, text, fontsize=8, color=INK2, va="top", ha="left")
""")

md(r"""
## 1. Load and clean

Cleaning steps (each one is applied in the cells below):

1. **Indian number format.** VAHAN prints `2,16,184`; strip the commas and cast to integers.
2. **One state key.** VAHAN's upper-case state names are the key. PIB names (`U.P`-style abbreviations, `Jammu & Kashmir`, `UT of D&NH and D&D`) are mapped to it with an explicit dictionary; the population file was keyed to VAHAN names when it was transcribed (Daman & Diu + Dadra & Nagar Haveli were added together to match VAHAN's merged UT).
3. **Drop VAHAN's `total` column** and recompute it, then check it matches.
4. **Maker names.** Merge spelling variants of the same company (e.g. `HERO ELECTRIC VEHICLES PVT. LTD` and `HERO ELECTRIC VEHICLE PVT LTD`).
5. **"Others" buckets.** When reading maker tables, makers with fewer than 100 units in a state were added into one `OTHERS (n makers each <100 units)` row; Telangana also has an `OTHERS` row reported by VAHAN itself. These rows are many small firms, so they are kept in the state total but left out of the concentration (HHI) calculation.
6. **Reconcile.** Every state's maker table must add up to that state's e-2W total.
""")

code(r"""
def to_int(s):
    return pd.to_numeric(s.astype(str).str.replace(",", "", regex=False).str.strip(), errors="raise").astype("int64")

def read_vahan(path):
    df = pd.read_csv(path, sep="|", dtype=str)
    df["state"] = df["state"].str.strip().str.upper()
    for c in df.columns.drop("state"):
        df[c] = to_int(df[c])
    return df

tot = read_vahan(RAW / "vahan_2w_total_by_state_year.psv")
ev = read_vahan(RAW / "vahan_e2w_by_state_year.psv")
years = ["2021", "2022", "2023", "2024", "2025"]
for name, df in [("all 2W", tot), ("e-2W", ev)]:
    assert (df[years].sum(axis=1) == df["total"]).all(), f"{name}: row totals do not match"
    print(f"{name}: {len(df)} states, VAHAN row totals check out")
tot, ev = tot.set_index("state")[years], ev.set_index("state")[years]

tot26 = read_vahan(RAW / "vahan_2w_total_2026_ytd.psv").set_index("state")["total_2w_2026_ytd"]
ev26 = read_vahan(RAW / "vahan_e2w_2026_ytd.psv").set_index("state")["e2w_2026_ytd"]
assert set(tot26.index) == set(tot.index) == set(ev.index) == set(ev26.index)

national = pd.DataFrame({
    "all_2w": tot.sum().tolist() + [tot26.sum()],
    "e_2w": ev.sum().tolist() + [ev26.sum()],
}, index=years + ["2026 YTD"])
national["penetration_pct"] = 100 * national["e_2w"] / national["all_2w"]
national
""")

code(r"""
PIB_TO_VAHAN = {
    "Jammu & Kashmir": "JAMMU AND KASHMIR", "Andaman & Nicobar": "ANDAMAN & NICOBAR ISLAND",
    "UT of D&NH and D&D": "UT OF DNH AND DD",
}
chg = pd.read_csv(RAW / "pib_public_evcs_by_state_aug2025.csv")
chg["state"] = chg["state"].map(lambda s: PIB_TO_VAHAN.get(s, s.upper()))
chg = chg.set_index("state")["public_ev_charging_stations"]
print("Charging stations: total", chg.sum(), "| states not matched to VAHAN:", sorted(set(chg.index) - set(tot.index)))

pop = pd.read_csv(RAW / "population_projection_1jul2025_thousands.csv").set_index("state")["population_2025_thousands"]
india_pop = pop.pop("INDIA")
print("Population: states not matched:", sorted(set(pop.index) ^ set(tot.index)), "| state sum vs India:", pop.sum(), india_pop)

pol = pd.read_csv(RAW / "state_ev_policy_2w_dec2026.csv").set_index("state")
""")

code(r"""
mk = pd.read_csv(RAW / "vahan_e2w_maker_2025.psv", sep="|", dtype=str)
mk["units_2025"] = to_int(mk["units_2025"])
mk["is_bucket"] = mk["maker"].str.startswith("OTHERS")

def clean_maker(m):
    m = m.upper().replace(".", "").replace("  ", " ").strip()
    m = m.replace("HERO ELECTRIC VEHICLES", "HERO ELECTRIC VEHICLE")
    if m.startswith("KINETIC GREEN ENERGY"):
        m = "KINETIC GREEN ENERGY & POWER SOLUTIONS LTD"
    return m

mk.loc[~mk["is_bucket"], "maker"] = mk.loc[~mk["is_bucket"], "maker"].map(clean_maker)
mk = mk.groupby(["state", "maker", "is_bucket"], as_index=False)["units_2025"].sum()

recon = mk.groupby("state")["units_2025"].sum().to_frame("maker_sum").join(ev["2025"])
recon["diff"] = recon["maker_sum"] - recon["2025"]
assert (recon["diff"] == 0).all()
print("Maker tables reconcile exactly with state e-2W totals for", len(recon), "states")

SHORT = {"TVS MOTOR COMPANY LTD": "TVS", "BAJAJ AUTO LTD": "Bajaj", "ATHER ENERGY LTD": "Ather",
         "OLA ELECTRIC TECHNOLOGIES PVT LTD": "Ola", "HERO MOTOCORP LTD": "Hero MotoCorp",
         "GREAVES ELECTRIC MOBILITY LTD": "Greaves", "E-SPRINTO GREEN ENERGY PVT LTD": "E-Sprinto"}
mk["short"] = mk["maker"].map(SHORT).fillna(mk["maker"].str.title())
""")

md(r"""
## 2. Which states are in scope

The study covers the **12 largest e-2W states by 2025 registrations**. Maker-level data was pulled for these 12. The cell below shows what share of the national market they hold.
""")

code(r"""
universe = ev["2025"].sort_values(ascending=False).head(12).index.tolist()
assert set(universe) == set(mk["state"])
share12 = ev.loc[universe, "2025"].sum() / ev["2025"].sum()
share12_26 = ev26[universe].sum() / ev26.sum()
print(f"12 states = {share12:.1%} of 2025 e-2W registrations and {share12_26:.1%} of 2026 YTD")
print("Next largest state outside scope:", ev["2025"].sort_values(ascending=False).index[12], ev["2025"].sort_values(ascending=False).iloc[12])
""")

md(r"""
## 3. Demand: size, growth, penetration

* **Size** = e-2W registrations, 1 Jan - 15 Dec 2026 (most recent data).
* **Growth** = compound annual growth rate (CAGR) of e-2W registrations, 2022 → 2025 (3 full years). 2021 is not used as the base because volumes were tiny and Covid-hit, which inflates growth rates.
* **Penetration** = e-2W share of all two-wheeler registrations, 2026 YTD. High penetration means buyers already accept e-2Ws (lower education cost for an entrant).
* 2026 YTD vs full-year 2025 is shown as a cross-check. It compares 11.5 months with 12, so it understates growth slightly, but the bias is the same for every state.
""")

code(r"""
d = pd.DataFrame(index=universe)
d["e2w_2022"], d["e2w_2025"], d["e2w_2026ytd"] = ev.loc[universe, "2022"], ev.loc[universe, "2025"], ev26[universe]
d["all2w_2026ytd"] = tot26[universe]
d["cagr_22_25_pct"] = 100 * ((d["e2w_2025"] / d["e2w_2022"]) ** (1 / 3) - 1)
d["growth_26ytd_vs_25_pct"] = 100 * (d["e2w_2026ytd"] / d["e2w_2025"] - 1)
d["penetration_25_pct"] = 100 * ev.loc[universe, "2025"] / tot.loc[universe, "2025"]
d["penetration_26ytd_pct"] = 100 * d["e2w_2026ytd"] / d["all2w_2026ytd"]
d["share_of_india_26ytd_pct"] = 100 * d["e2w_2026ytd"] / ev26.sum()
d.sort_values("e2w_2026ytd", ascending=False).round(1)
""")

code(r"""
fig, ax = plt.subplots(figsize=(7.5, 3.6))
x = np.arange(len(national))
ax.bar(x, national["e_2w"] / 1e5, width=0.55, color=BLUE)
for i, (v, p) in enumerate(zip(national["e_2w"] / 1e5, national["penetration_pct"])):
    ax.text(i, v + 0.3, f"{v:.1f}L\n{p:.1f}% of 2W", ha="center", va="bottom", fontsize=8.5, color=INK)
ax.set_xticks(x, national.index)
ax.set_ylabel("e-2W registrations (lakh)")
ax.set_ylim(0, national["e_2w"].max() / 1e5 * 1.3)
ax.yaxis.grid(True, color=GRID); ax.set_axisbelow(True)
ax.set_title("India e-2W registrations grew 13x from 2021 to 2026 YTD")
note(ax, "Source: VAHAN4 dashboard (fuel = ELECTRIC(BOV) + PURE EV), accessed 15 Dec 2026. 2026 = 1 Jan - 15 Dec. 1 lakh = 100,000.")
save(fig, "01_national_trend.png")
""")

code(r"""
s = d.sort_values("e2w_2026ytd")
fig, axes = plt.subplots(1, 2, figsize=(10, 4.6), sharey=True, gridspec_kw={"wspace": 0.08})
axes[0].barh(s.index.str.title(), s["e2w_2026ytd"] / 1e3, color=BLUE, height=0.6)
for y, v in enumerate(s["e2w_2026ytd"] / 1e3):
    axes[0].text(v + 3, y, f"{v:,.0f}k", va="center", fontsize=8.5)
axes[0].set_xlabel("e-2W registrations, 2026 YTD (thousand)")
axes[0].set_title("Size")
axes[1].barh(s.index.str.title(), s["cagr_22_25_pct"], color=BLUE, height=0.6)
for y, v in enumerate(s["cagr_22_25_pct"]):
    axes[1].text(max(v, 0) + 1, y, f"{v:.0f}%", va="center", fontsize=8.5)
axes[1].axvline(0, color=AXIS, lw=1)
axes[1].set_xlabel("CAGR of e-2W registrations, 2022-2025 (%)")
axes[1].set_title("Growth")
for ax in axes:
    ax.xaxis.grid(True, color=GRID); ax.set_axisbelow(True); ax.tick_params(axis="y", length=0)
    ax.set_xlim(min(0, ax.get_xlim()[0]), ax.get_xlim()[1] * 1.12)
note(axes[0], "Source: VAHAN4 dashboard, accessed 15 Dec 2026. 2026 YTD = 1 Jan - 15 Dec 2026.")
save(fig, "02_state_size_growth.png")
""")

code(r"""
fig, ax = plt.subplots(figsize=(7.5, 5))
ax.scatter(d["penetration_26ytd_pct"], d["cagr_22_25_pct"], s=d["e2w_2026ytd"] / 700, color=BLUE,
           alpha=0.85, edgecolor="white", linewidth=1.5)
# label offsets (points) chosen by eye so names do not overlap; negative dx = label on the left
offsets = {"MAHARASHTRA": (18, -3), "TAMIL NADU": (-16, 2), "ANDHRA PRADESH": (-12, -4), "KERALA": (-12, 0),
           "KARNATAKA": (16, 0), "TELANGANA": (12, 3), "ODISHA": (13, 0)}
for st, r in d.iterrows():
    dx, dy = offsets.get(st, (10, 0))
    ax.annotate(st.title(), (r["penetration_26ytd_pct"], r["cagr_22_25_pct"]), xytext=(dx, dy),
                textcoords="offset points", fontsize=8.5, ha="left" if dx > 0 else "right", va="center")
nat_pen = national.loc["2026 YTD", "penetration_pct"]
ax.axvline(nat_pen, color=AXIS, lw=1, ls="--", zorder=0)
ax.text(nat_pen + 0.15, 74, f"India average {nat_pen:.1f}%", fontsize=8, color=INK2, va="top")
ax.set_xlim(3, 19); ax.set_ylim(-8, 76)
ax.set_xlabel("EV share of all two-wheeler registrations, 2026 YTD (%)")
ax.set_ylabel("e-2W CAGR, 2022-2025 (%)")
ax.grid(True, color=GRID); ax.set_axisbelow(True)
ax.set_title("Adoption vs growth (bubble size = 2026 YTD e-2W volume)")
note(ax, "Source: VAHAN4 dashboard, accessed 15 Dec 2026.")
save(fig, "03_penetration_vs_growth.png")
""")

md(r"""
## 4. Competition: how concentrated is each state?

* **Top-3 share** = share of the state's 2025 e-2W registrations taken by its 3 largest makers.
* **HHI** (Herfindahl-Hirschman Index) = sum of squared market shares (in %), from 0 (perfectly fragmented) to 10,000 (monopoly). By the usual antitrust reading, above 2,500 is highly concentrated and 1,500-2,500 moderately concentrated.
* The `OTHERS` buckets are left out of the HHI, so HHI is a slight **lower bound**. Even if Telangana's 2,324-unit VAHAN `OTHERS` row were one firm, it would add only about 15 points.
""")

code(r"""
named = mk[~mk["is_bucket"]].copy()
named["share_pct"] = 100 * named["units_2025"] / named["state"].map(ev["2025"])
comp = named.groupby("state").agg(
    hhi=("share_pct", lambda s: (s ** 2).sum()),
    top3_share_pct=("share_pct", lambda s: s.nlargest(3).sum()),
    n_makers_100plus=("share_pct", "size"),
)
lead = named.sort_values("share_pct", ascending=False).groupby("state").head(3)
comp["top3_makers"] = lead.groupby("state").apply(lambda g: ", ".join(f"{a} {b:.0f}%" for a, b in zip(g["short"], g["share_pct"])), include_groups=False)
comp["leader"] = lead.groupby("state")["short"].first()
d = d.join(comp)
d[["hhi", "top3_share_pct", "n_makers_100plus", "top3_makers"]].sort_values("hhi").round(0)
""")

code(r"""
nat_mk = named.groupby("short")["units_2025"].sum().sort_values(ascending=False)
print("Share of the 12 states' 2025 e-2W volume:")
print((100 * nat_mk / ev.loc[universe, "2025"].sum()).head(8).round(1).to_string())
""")

code(r"""
MAKERS = ["TVS", "Bajaj", "Ather", "Ola", "Hero MotoCorp", "Greaves"]
sh = named.pivot_table(index="state", columns="short", values="share_pct", aggfunc="sum").fillna(0)
sh = sh[MAKERS]
sh["All others"] = 100 - sh.sum(axis=1)
order = d.sort_values("hhi").index
sh = sh.loc[order[::-1]]

fig, ax = plt.subplots(figsize=(10, 5.2))
left = np.zeros(len(sh))
for col, c in zip(sh.columns, CAT + [OTHER]):
    ax.barh(sh.index.str.title(), sh[col], left=left, color=c, height=0.62, edgecolor="white", linewidth=1.5, label=col)
    for y, (l, w) in enumerate(zip(left, sh[col])):
        if w >= 7:
            ax.text(l + w / 2, y, f"{w:.0f}", ha="center", va="center", fontsize=8,
                    color="#0b0b0b" if c in ("#f2a600", OTHER) else "white")
    left += sh[col].values
for y, st in enumerate(sh.index):
    ax.text(101.5, y, f"HHI {d.loc[st, 'hhi']:,.0f}", va="center", fontsize=8.5, color=INK2)
ax.set_xlim(0, 100); ax.set_xlabel("Share of 2025 e-2W registrations (%)")
ax.tick_params(axis="y", length=0)
ax.legend(ncol=7, loc="lower left", bbox_to_anchor=(0, 1.0), frameon=False, fontsize=8.5, handlelength=1, columnspacing=1)
ax.set_title("Maker shares by state, least concentrated at top", pad=26)
note(ax, "Source: VAHAN4 dashboard, Y-axis = Maker, calendar year 2025, accessed 15 Dec 2026. HHI computed on named makers (>=100 units).")
save(fig, "04_maker_share.png")
""")

md(r"""
## 5. Charging infrastructure

* **Chargers per lakh people** = public EV charging stations (PIB, Aug 2025) / projected population (1 July 2025). Used in the score.
* **Chargers per 1,000 e-2Ws on the road** = stations / e-2Ws registered 2021-2025. This stock proxy ignores pre-2021 vehicles and scrapping. Shown for context.
* Caveat: most e-2W owners charge at home, and the PIB count is all public stations (mostly built for cars). It is a weak signal, so it carries only 15% weight.
""")

code(r"""
d["chargers"] = chg[universe]
d["pop_lakh"] = pop[universe] / 100            # thousands -> lakh
d["chargers_per_lakh_pop"] = d["chargers"] / d["pop_lakh"]
d["e2w_stock_21_25"] = ev.loc[universe, years].sum(axis=1)
d["chargers_per_1000_e2w"] = 1000 * d["chargers"] / d["e2w_stock_21_25"]
print("India: chargers per lakh pop =", round(chg.sum() / (india_pop / 100), 2), "| per 1,000 e-2W =", round(1000 * chg.sum() / ev[years].sum().sum(), 1))
d[["chargers", "chargers_per_lakh_pop", "chargers_per_1000_e2w"]].sort_values("chargers_per_lakh_pop", ascending=False).round(2)
""")

code(r"""
fig, axes = plt.subplots(1, 2, figsize=(10, 4.4), gridspec_kw={"wspace": 0.45})
for ax, col, lab, fmt in [(axes[0], "chargers_per_lakh_pop", "Public charging stations per lakh people", "{:.1f}"),
                          (axes[1], "chargers_per_1000_e2w", "Public charging stations per 1,000 e-2Ws (2021-25 registrations)", "{:.1f}")]:
    s = d[col].sort_values()
    ax.barh(s.index.str.title(), s, color=BLUE, height=0.6)
    for y, v in enumerate(s):
        ax.text(v + s.max() * 0.02, y, fmt.format(v), va="center", fontsize=8.5)
    ax.set_xlabel(lab, fontsize=9); ax.tick_params(axis="y", length=0)
    ax.xaxis.grid(True, color=GRID); ax.set_axisbelow(True); ax.set_xlim(0, s.max() * 1.18)
axes[0].set_title("Charging density")
axes[1].set_title("Chargers relative to e-2W fleet")
note(axes[0], "Sources: PIB PRID 2151390 (1 Aug 2025); MoHFW population projections (1 Jul 2025); VAHAN4. Accessed 15 Dec 2026.")
save(fig, "05_charging.png")
""")

md(r"""
## 6. State policy score (0-3)

A deliberately simple rubric, so a reader can check it:

| Component | Points |
|---|---|
| e-2W road tax: 100% exemption in force during 2026 | 2 |
| e-2W road tax: partial / reduced, or the exemption lapsed during 2026 | 1 |
| State purchase or SGST incentive for e-2W in force during 2026 | +1 |

Evidence quality varies: some rows rest on the official notification, others on press reports. That is logged per state in `state_ev_policy_2w_dec2026.csv`. Because of this, one sensitivity scenario sets the policy weight to zero.
""")

code(r"""
d["policy_score"] = pol.loc[universe, "road_tax_score"] + pol.loc[universe, "purchase_incentive_score"]
d["policy_evidence"] = pol.loc[universe, "evidence"]
d[["policy_score", "policy_evidence"]].join(pol[["road_tax_note"]]).sort_values("policy_score", ascending=False)
""")

md(r"""
## 7. Attractiveness score

Each metric is rescaled to 0-100 across the 12 states (min-max: worst state = 0, best = 100). For competition the scale is flipped, so a **less** concentrated market scores higher: an entrant can more easily win share where no incumbent dominates. Then a weighted sum is taken.

**Base-case weights** (they sum to 100):

| Lens | Metric | Weight | Why |
|---|---|---|---|
| Size | e-2W units, 2026 YTD | 25 | Volume is what an entrant can sell into |
| Growth | CAGR 2022-25 | 20 | Fast-growing markets have more new buyers up for grabs |
| Adoption | EV penetration 2026 YTD | 10 | Buyers already convinced; less education spend |
| Competition | inverse HHI | 15 | Fragmented markets are easier to break into |
| Infrastructure | chargers per lakh people | 15 | Reduces range anxiety |
| Policy | policy score 0-3 | 15 | Road-tax waivers lower on-road price |
""")

code(r"""
METRICS = {"size": "e2w_2026ytd", "growth": "cagr_22_25_pct", "adoption": "penetration_26ytd_pct",
           "competition": "hhi", "infra": "chargers_per_lakh_pop", "policy": "policy_score"}
norm = pd.DataFrame(index=universe)
for k, col in METRICS.items():
    x = d[col].astype(float)
    norm[k] = 100 * (x - x.min()) / (x.max() - x.min())
norm["competition"] = 100 - norm["competition"]   # low HHI = attractive

SCENARIOS = {
    "Base case":        dict(size=25, growth=20, adoption=10, competition=15, infra=15, policy=15),
    "Demand-led":       dict(size=40, growth=25, adoption=10, competition=10, infra=10, policy=5),
    "Policy-neutral":   dict(size=30, growth=25, adoption=10, competition=20, infra=15, policy=0),
    "Entrant-friendly": dict(size=20, growth=15, adoption=10, competition=25, infra=20, policy=10),
    "Equal weights":    dict(size=100/6, growth=100/6, adoption=100/6, competition=100/6, infra=100/6, policy=100/6),
}
for k, w in SCENARIOS.items():
    assert abs(sum(w.values()) - 100) < 1e-9, k

scores = pd.DataFrame({k: sum(norm[m] * w[m] for m in w) / 100 for k, w in SCENARIOS.items()})
ranks = scores.rank(ascending=False, method="min").astype(int)
base = scores["Base case"].sort_values(ascending=False)
summary = norm.round(0).join(scores["Base case"].round(1).rename("score")).loc[base.index]
summary
""")

code(r"""
LABELS = {"size": "Size", "growth": "Growth", "adoption": "Adoption", "competition": "Competition\n(low HHI)",
          "infra": "Charging", "policy": "Policy"}
mat = summary[list(LABELS)]
fig, ax = plt.subplots(figsize=(8.6, 5.4))
ax.imshow(mat.values, cmap=SEQ, vmin=0, vmax=100, aspect="auto")
for i in range(mat.shape[0]):
    for j in range(mat.shape[1]):
        v = mat.values[i, j]
        ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=8.5, color="white" if v >= 55 else INK)
ax.set_xticks(range(mat.shape[1]), [f"{LABELS[k]}\n{SCENARIOS['Base case'][k]}%" for k in LABELS], fontsize=8.5)
ax.set_yticks(range(mat.shape[0]), [f"{s.title()}  ({summary.loc[s, 'score']:.0f})" for s in mat.index])
ax.tick_params(length=0); ax.xaxis.tick_top()
for sp in ax.spines.values(): sp.set_visible(False)
ax.set_title("Component scores (0-100) and base-case weighted score in brackets", pad=40)
note(ax, "Each metric min-max scaled across the 12 states. Weights shown under each lens. Sources as in README.")
save(fig, "06_score_components.png")
""")

md(r"""
## 8. Sensitivity: does the top 3 survive different weights?

Four alternative weightings. **Demand-led** puts volume first. **Policy-neutral** drops policy, where the evidence is weakest. **Entrant-friendly** puts low competition and charging first. **Equal weights** is the "no judgement" baseline.
""")

code(r"""
rk = ranks.loc[base.index]
top3_count = (rk <= 3).sum(axis=1)
print("Times in top 3 across", len(SCENARIOS), "weightings:")
print(top3_count[top3_count > 0].to_string())
print("\nRank range per state:", (rk.min(axis=1).astype(str) + "-" + rk.max(axis=1).astype(str)).head(6).to_dict())
pd.DataFrame({k: [w[m] for m in METRICS] for k, w in SCENARIOS.items()}, index=list(METRICS)).round(1)
""")

code(r"""
fig, ax = plt.subplots(figsize=(8.2, 5.4))
cm = LinearSegmentedColormap.from_list("rank", ["#0e3d7e", "#338ced", "#9dc8f7", "#f4f8fd"])
ax.imshow(rk.values, cmap=cm, vmin=1, vmax=12, aspect="auto")
for i in range(rk.shape[0]):
    for j in range(rk.shape[1]):
        v = rk.values[i, j]
        ax.text(j, i, f"#{v}", ha="center", va="center", fontsize=9, color="white" if v <= 5 else INK,
                fontweight="bold" if v <= 3 else "normal")
ax.set_xticks(range(rk.shape[1]), [c.replace("-", "-\n", 1) if len(c) > 12 else c for c in rk.columns], fontsize=8.5)
ax.set_yticks(range(rk.shape[0]), [s.title() for s in rk.index])
ax.tick_params(length=0); ax.xaxis.tick_top()
for sp in ax.spines.values(): sp.set_visible(False)
ax.set_title("State rank under five weightings (1 = most attractive)", pad=36)
note(ax, "Weights per scenario are listed in the notebook and README.")
save(fig, "07_sensitivity_ranks.png")
""")

md(r"""
## 9. Rough market sizing for the recommended states

**Assumptions (not data; change them in the cell below):**

* Market volume = 2026 YTD e-2W registrations (1 Jan - 15 Dec). This is a slight **under**-count of the 2026 year and is held flat (no growth) for the entrant scenarios, which keeps the sizing conservative.
* Average selling price (ASP) = **₹1.2 lakh** per e-2W, with a ₹1.0-1.4 lakh range. This is an assumed figure, not taken from a dataset.
* Entrant share = **1% in year 1, 3% by year 3**. Assumed; for reference, the 6th-largest maker in these 12 states held the share shown in section 4.
* ₹1 crore = ₹100 lakh = ₹10 million.
""")

code(r"""
ASP_LAKH = {"low": 1.0, "base": 1.2, "high": 1.4}
SHARE = {"Year 1": 0.01, "Year 3": 0.03}
top3 = base.index[:3].tolist()
rows = []
GROUPS = {st.title(): [st] for st in top3} | {"Top 3 combined": top3, "All 12 states": universe}
for label, sts in GROUPS.items():
    units = int(d.loc[sts, "e2w_2026ytd"].sum())
    r = {"state": label, "units_2026ytd": units,
         "market_value_cr_base": units * ASP_LAKH["base"] / 100,
         "market_value_cr_range": f"{units * ASP_LAKH['low'] / 100:,.0f} - {units * ASP_LAKH['high'] / 100:,.0f}"}
    for k, s in SHARE.items():
        r[f"entrant_units_{k}"] = round(units * s)
        r[f"entrant_revenue_cr_{k}"] = units * s * ASP_LAKH["base"] / 100
    rows.append(r)
sizing = pd.DataFrame(rows).set_index("state")
top3_units = d.loc[top3, "e2w_2026ytd"].sum()
print(f"Top 3 combined: {top3_units:,} units = {top3_units * ASP_LAKH['base'] / 100:,.0f} crore at base ASP;",
      f"Year-3 entrant (3%): {top3_units * 0.03:,.0f} units, {top3_units * 0.03 * ASP_LAKH['base'] / 100:,.0f} crore")
sizing.round(0)
""")

md(r"""
## 10. Save outputs
""")

code(r"""
d.join(norm.add_prefix("norm_")).join(scores.add_prefix("score_")).join(ranks.add_prefix("rank_")).round(3) \
    .rename_axis("state").to_csv(OUT / "state_metrics_scores.csv")
national.round(3).to_csv(OUT / "national_trend.csv")
named.sort_values(["state", "units_2025"], ascending=[True, False]).round(3).to_csv(OUT / "maker_share_2025.csv", index=False)
sizing.round(1).to_csv(OUT / "market_sizing_top3.csv")

key = {
    "national": {k: {c: (round(float(v), 2) if isinstance(v, float) else int(v)) for c, v in r.items()} for k, r in national.iterrows()},
    "universe_share_2025_pct": round(100 * share12, 1), "universe_share_2026ytd_pct": round(100 * share12_26, 1),
    "base_ranking": [(s, round(float(v), 1)) for s, v in base.items()],
    "top3": top3, "top3_count": top3_count.to_dict(),
    "ranks": rk.to_dict(orient="index"),
    "top3_units_2026ytd": int(top3_units),
}
(OUT / "key_numbers.json").write_text(json.dumps(key, indent=1, default=int))
print(json.dumps({k: key[k] for k in ["top3", "base_ranking", "top3_count"]}, indent=1, default=int))
""")

nb = nbf.v4.new_notebook()
nb["cells"] = cells
nb["metadata"]["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
out = ROOT / "notebooks" / "ev_2w_market_entry.ipynb"
nbf.write(nb, out)
print("wrote", out)

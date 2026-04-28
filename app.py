import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(page_title="Credit Risk Simulator", layout="wide", page_icon="💳")

# =====================
# STYLE
# =====================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.main { background: #f5f7fb; }

.card {
    background: white; padding: 22px 24px; border-radius: 16px;
    box-shadow: 0 2px 12px rgba(0,0,0,0.06); margin-bottom: 18px;
}
.card-title {
    font-family: 'Syne', sans-serif; font-size: 15px; font-weight: 700;
    color: #111827; margin-bottom: 14px; letter-spacing: -0.2px;
}
.card-dark {
    background: #0f172a; padding: 22px 24px; border-radius: 16px;
    margin-bottom: 18px; color: #e2e8f0;
}
.card-dark .card-title { color: #f8fafc; }

/* ── M3: OFFER LETTER TABLE ── */
.offer-table { width:100%; border-collapse:collapse; font-size:13px; }
.offer-table td { padding:9px 12px; border-bottom:1px solid #f1f5f9; color:#374151; }
.offer-table td:first-child { color:#6b7280; font-size:12px; }
.offer-table td:last-child { font-weight:600; text-align:right; font-family:'Syne',sans-serif; }
.offer-table tr:last-child td { border-bottom:none; }
.offer-table .total-row td { border-top:2px solid #e5e7eb; font-weight:700; color:#111827; font-size:14px; }
.offer-table .fee-row td { color:#dc2626; }

/* ── M4: STATUS BADGE ── */
.status-badge {
    display:inline-flex; align-items:center; gap:10px;
    padding:10px 20px; border-radius:12px; font-family:'Syne',sans-serif;
    font-size:15px; font-weight:700; margin-bottom:12px;
}
.status-likely      { background:#d1fae5; color:#065f46; border:1.5px solid #6ee7b7; }
.status-borderline  { background:#fef9c3; color:#854d0e; border:1.5px solid #fde68a; }
.status-unlikely    { background:#fee2e2; color:#991b1b; border:1.5px solid #fca5a5; }

/* ── M2: SCENARIO TABLE ── */
.scenario-table { width:100%; border-collapse:collapse; font-size:13px; }
.scenario-table th { padding:8px 12px; background:#f1f5f9; color:#64748b;
    font-size:11px; font-weight:600; text-transform:uppercase; letter-spacing:0.4px; text-align:left; }
.scenario-table td { padding:10px 12px; border-bottom:1px solid #f1f5f9; color:#374151; }
.scenario-table td:not(:first-child) { text-align:center; }
.scenario-table tr:last-child td { border-bottom:none; }
.delta-good { color:#059669; font-weight:600; }
.delta-warn { color:#d97706; font-weight:600; }
.delta-bad  { color:#dc2626; font-weight:600; }

/* ── M5: GOVERNANCE TABLE ── */
.gov-table { width:100%; border-collapse:collapse; font-size:13px; }
.gov-table td { padding:9px 12px; border-bottom:1px solid #1e293b; color:#94a3b8; }
.gov-table td:first-child { font-weight:600; color:#e2e8f0; white-space:nowrap; }
.gov-table td:last-child { color:#64748b; font-size:12px; }
.gov-table tr:last-child td { border-bottom:none; }
.gov-active td { background:#1e3a5f !important; color:#93c5fd !important; }
.gov-active td:first-child { color:#60a5fa !important; }

/* ── REMAINING INCOME BANNER ── */
.rem-box {
    border-radius: 14px; padding: 18px 22px; margin-bottom: 16px;
    border: 1.5px solid #6ee7b7;
    background: linear-gradient(135deg,#ecfdf5,#f0fdf4);
}
.rem-box.warn   { border-color:#fde68a; background:linear-gradient(135deg,#fefce8,#fef9c3); }
.rem-box.danger { border-color:#fca5a5; background:linear-gradient(135deg,#fff1f2,#fee2e2); }

/* ── FACTOR ROWS ── */
.factor-row {
    display:flex; align-items:center; gap:10px;
    padding:8px 0; border-bottom:1px solid #f1f5f9; font-size:13px;
}
.factor-row:last-child { border-bottom:none; }

/* ── WATERFALL ROW ── */
.wfall { display:flex; justify-content:space-between; align-items:center;
         padding:9px 0; border-bottom:1px solid #1e293b; font-size:13px; }
.wfall:last-child { border-bottom:none; }
.wfall-val { font-family:'Syne',sans-serif; font-weight:700; font-size:14px; }
.wfall.total-row { border-top:1.5px solid #334155; margin-top:4px; padding-top:12px; }

/* ── PROVISION TABLE ── */
.prov-table { width:100%; border-collapse:collapse; font-size:13px; }
.prov-table th { padding:9px 12px; background:#1e293b; color:#94a3b8;
                 font-size:11px; font-weight:600; text-align:center; letter-spacing:0.4px; }
.prov-table th:first-child { text-align:left; }
.prov-table td { padding:10px 12px; border-bottom:1px solid #1e293b;
                 text-align:center; color:#e2e8f0; font-size:13px; }
.prov-table td:first-child { text-align:left; font-weight:500; }
.prov-table tr:last-child td { border-bottom:none; }
.prov-active td { background:#1e293b; font-weight:700; color:#fff; }

/* ── STRESS TABLE ── */
.stress-table { width:100%; border-collapse:collapse; font-size:13px; }
.stress-table th { text-align:center; padding:8px 12px; background:#1e293b;
                   color:#94a3b8; font-size:11px; font-weight:600; letter-spacing:0.4px; }
.stress-table th:first-child { text-align:left; }
.stress-table td { padding:9px 12px; border-bottom:1px solid #f1f5f9; text-align:center; }
.stress-table td:first-child { text-align:left; font-weight:500; color:#374151; }
.stress-table .fail { color:#dc2626; font-weight:600; }
.stress-table .pass { color:#059669; font-weight:600; }
.stress-table .warn { color:#d97706; font-weight:600; }

/* ── SCORECARD TABLE ── */
.sc-table { width:100%; border-collapse:collapse; font-size:13px; }
.sc-table th { text-align:left; padding:8px 10px; background:#f1f5f9; color:#64748b;
               font-weight:600; font-size:11px; text-transform:uppercase; letter-spacing:0.5px; }
.sc-table td { padding:9px 10px; border-bottom:1px solid #f1f5f9; color:#374151; }
.sc-bar-track { width:100%; height:6px; background:#e5e7eb; border-radius:999px; overflow:hidden; }
.sc-bar { height:100%; border-radius:999px; }

/* ── AMORT TABLE ── */
.amort-table { width:100%; border-collapse:collapse; font-size:12px; }
.amort-table th { text-align:right; padding:7px 10px; background:#0f172a;
                  color:#94a3b8; font-size:11px; font-weight:600; letter-spacing:0.4px; }
.amort-table th:first-child { text-align:left; }
.amort-table td { padding:7px 10px; border-bottom:1px solid #f1f5f9;
                  text-align:right; color:#374151; font-size:12px; }
.amort-table td:first-child { text-align:left; font-weight:500; color:#111827; }
.amort-table tr:hover td { background:#f8fafc; }

/* ── CHIPS & BADGES ── */
.chip { display:inline-flex; align-items:center; gap:5px; padding:5px 13px;
        border-radius:999px; font-size:12px; font-weight:600; }
.chip-healthy   { background:#d1fae5; color:#065f46; }
.chip-stretched { background:#fef9c3; color:#854d0e; }
.chip-burden    { background:#fee2e2; color:#991b1b; }
.badge { display:inline-block; padding:3px 11px; border-radius:999px;
         font-size:11px; font-weight:600; letter-spacing:0.3px; }
.badge-green  { background:#d1fae5; color:#065f46; }
.badge-yellow { background:#fef9c3; color:#854d0e; }
.badge-red    { background:#fee2e2; color:#991b1b; }

[data-testid="metric-container"] {
    background:#f8fafc; border-radius:10px;
    padding:12px 14px !important; border:1px solid #e2e8f0;
}
hr.divider { border:none; border-top:1px solid #f1f5f9; margin:16px 0; }
</style>
""", unsafe_allow_html=True)


# =====================
# HELPERS
# =====================
def fmt_vnd(value):
    if abs(value) >= 1_000_000_000: return f"{value/1_000_000_000:,.2f} B"
    if abs(value) >= 1_000_000:     return f"{value/1_000_000:,.2f} M"
    return f"{value:,.0f} ₫"

def fmt_m(value): return f"{value/1_000_000:,.2f} M"

def calc_repayment(loan, monthly_rate, tenor):
    if monthly_rate == 0:
        equal_payment = loan / tenor
    else:
        equal_payment = loan * monthly_rate / (1 - (1 + monthly_rate) ** (-tenor))
    equal_total    = equal_payment * tenor
    equal_interest = equal_total - loan
    fixed_principal  = loan / tenor
    declining_first  = fixed_principal + loan * monthly_rate
    declining_last   = fixed_principal + fixed_principal * monthly_rate
    declining_int    = monthly_rate * loan * (tenor + 1) / 2
    declining_total  = loan + declining_int
    return {
        "equal_payment": equal_payment, "equal_total": equal_total,
        "equal_interest": equal_interest, "fixed_principal": fixed_principal,
        "declining_first": declining_first, "declining_last": declining_last,
        "declining_interest": declining_int, "declining_total": declining_total,
    }

def amortization_schedule(loan, monthly_rate, tenor, method="EMI", equal_pmt=None):
    balance, rows = loan, []
    for m in range(1, tenor + 1):
        interest  = balance * monthly_rate
        if method == "declining":
            principal = loan / tenor
        else:
            principal = (equal_pmt or 0) - interest
        principal = min(principal, balance)
        balance   = max(balance - principal, 0)
        rows.append({"Month": m, "Opening Balance": balance + principal,
                     "Principal": principal, "Interest": interest,
                     "Payment": principal + interest, "Closing Balance": balance})
    return pd.DataFrame(rows)

def affordability_status(pti):
    if pti <= 0.30: return "Healthy",    "chip-healthy",   "✓"
    if pti <= 0.45: return "Stretched",  "chip-stretched", "!"
    return              "High Burden", "chip-burden",    "✗"

def early_repay(loan, mr, tenor, extra, base_emi):
    """Returns (months_to_payoff, total_interest) with extra monthly payment on top of EMI."""
    bal, total_int, month = loan, 0.0, 0
    while bal > 0.01 and month < tenor * 2:
        interest   = bal * mr
        total_int += interest
        principal  = min(base_emi - interest + extra, bal)
        if principal <= 0:
            break
        bal   = max(bal - principal, 0)
        month += 1
    return month, total_int


# =====================
# SCORECARD MODEL
# =====================
SCORECARD_FACTORS = [
    ("Credit Score",         0.30),
    ("Payment-to-Income",    0.20),
    ("Debt-to-Income",       0.15),
    ("Loan-to-Income",       0.15),
    ("Occupation Stability", 0.12),
    ("Tenor Risk",           0.08),
]
FACTOR_CONTROLLABLE = {
    "Payment-to-Income":  "Reduce loan amount or increase income.",
    "Loan-to-Income":     "Reduce loan amount.",
    "Tenor Risk":         "Shorten tenor (raises payment, improves score).",
}

def score_credit(c): return min(max((c - 300) / 550 * 100, 0), 100)
def score_pti(p):    return 100 if p<=.25 else 80 if p<=.35 else 55 if p<=.45 else 30 if p<=.55 else 0
def score_dti(d):    return 100 if d<=.35 else 75 if d<=.45 else 45 if d<=.55 else 20 if d<=.65 else 0
def score_lti(l):    return 100 if l<=4   else 70 if l<=8   else 40 if l<=12  else 10
def score_occ(o):
    return {"Engineer":95,"Healthcare Worker":90,"Teacher":88,"Office Worker":82,
            "Business Owner":70,"Sales":65,"Self-employed":55,"Driver":45,
            "Student":20,"Unemployed":0}.get(o,50)
def score_tenor(t):  return 100 if t<=12 else 80 if t<=24 else 60 if t<=36 else 40 if t<=48 else 20

def build_scorecard(credit, pti, dti, lti, occ, tenor):
    raw = [score_credit(credit), score_pti(pti), score_dti(dti),
           score_lti(lti), score_occ(occ), score_tenor(tenor)]
    wts = [f[1] for f in SCORECARD_FACTORS]
    wtd = [r*w for r,w in zip(raw,wts)]
    total = sum(wtd)
    return raw, wtd, total, int(300 + total/100*550)

def get_risk_premium(pd_v):
    if   pd_v < 0.05:  return 2,  "< 5%"
    elif pd_v < 0.15:  return 5,  "5% – 15%"
    elif pd_v < 0.30:  return 8,  "15% – 30%"
    else:              return 12, "> 30%"


# =====================
# HEADER + TOGGLE
# =====================
st.markdown("""
<div style="display:flex;align-items:center;gap:16px;margin-bottom:8px;">
  <span style="font-family:'Syne',sans-serif;font-size:22px;font-weight:800;letter-spacing:-0.5px;">
    💳 Credit Risk Simulator
  </span>
</div>
""", unsafe_allow_html=True)

persona     = st.radio("View as", ["🧍 Borrower", "🏦 Lender"],
                       horizontal=True, label_visibility="collapsed")
is_borrower = persona == "🧍 Borrower"
st.markdown("---")


# =====================
# SIDEBAR
# =====================
st.sidebar.markdown("### 📋 Loan Parameters")
income     = st.sidebar.slider("Monthly Income (Million VND)", 5, 200, 20)
loan       = st.sidebar.slider("Loan Amount (Million VND)",    5, 500,  50)
tenor      = st.sidebar.slider("Loan Tenor (Months)",          6,  60,  24)
credit     = st.sidebar.slider("Credit Score (CIC)",         300, 850, 600)
st.sidebar.caption("💡 Check your CIC score via the State Bank of Vietnam portal.")
occupation = st.sidebar.selectbox("Occupation", [
    "Engineer","Healthcare Worker","Teacher","Office Worker",
    "Business Owner","Sales","Self-employed","Driver","Student","Unemployed"])
BASE_RATE    = 12.0
COST_FUNDS   = 6.0
LGD          = 0.60
CAPITAL_RT   = 0.08
INSUR_FEE_PCT = 0.01   # M3: 1% processing fee — standard Vietnamese retail
st.sidebar.caption(f"Base rate: {BASE_RATE:.0f}%/yr · Cost of funds: {COST_FUNDS:.0f}% ·  fee: {INSUR_FEE_PCT:.0%}")


# =====================
# CORE CALCULATIONS
# =====================
income_vnd    = income * 1_000_000
loan_vnd      = loan   * 1_000_000
base_mrate    = BASE_RATE / 12 / 100

base_terms    = calc_repayment(loan_vnd, base_mrate, tenor)
base_payment  = max(base_terms["declining_first"], base_terms["equal_payment"])
existing_debt = income_vnd * 0.20
pti_base      = base_payment / income_vnd
dti_base      = (existing_debt + base_payment) / income_vnd
lti           = loan_vnd / income_vnd

raw_scores, weighted_scores, total_score, a_score = build_scorecard(
    credit, pti_base, dti_base, lti, occupation, tenor)

pd_val             = 1 / (1 + np.exp((a_score - 575) / 55))
expected_loss_base = pd_val * LGD * loan_vnd
risk_premium, pd_band = get_risk_premium(pd_val)

offered_rate  = BASE_RATE + risk_premium
monthly_rate  = offered_rate / 12 / 100

terms         = calc_repayment(loan_vnd, monthly_rate, tenor)
emi           = terms["equal_payment"]
emi_total     = terms["equal_total"]
emi_interest  = terms["equal_interest"]
dec_first     = terms["declining_first"]
dec_last      = terms["declining_last"]
dec_interest  = terms["declining_interest"]
dec_total     = terms["declining_total"]

dec_pti       = dec_first / income_vnd
emi_pti       = emi       / income_vnd
dec_dti       = (existing_debt + dec_first) / income_vnd
emi_dti       = (existing_debt + emi)       / income_vnd
emi_int_share = emi_interest / emi_total
dec_int_share = dec_interest / dec_total

if   a_score >= 620: decision = "APPROVE"
elif a_score >= 520: decision = "CONDITIONAL"
else:                decision = "REJECT"

# M3: Offer terms
insurance_fee  = loan_vnd * INSUR_FEE_PCT
net_disbursed   = loan_vnd - insurance_fee
total_cost_borr = emi_interest + insurance_fee   # total cost of borrowing

# Recommended loan @ 30% PTI ceiling
safe_payment  = income_vnd * 0.30
rec_emi_loan  = safe_payment * (1-(1+monthly_rate)**(-tenor)) / monthly_rate
rec_dec_loan  = safe_payment / ((1/tenor) + monthly_rate)
rec_loan      = min(rec_emi_loan, rec_dec_loan)
rec_dec_first = (rec_loan/tenor) + rec_loan*monthly_rate
rec_emi_pay   = rec_loan * monthly_rate / (1-(1+monthly_rate)**(-tenor))

risk_composite = min(emi_pti*.4 + emi_dti*.4 + (lti/10)*.2, 1.0)

# Amortization
df_dec = amortization_schedule(loan_vnd, monthly_rate, tenor, "declining")
df_emi = amortization_schedule(loan_vnd, monthly_rate, tenor, "EMI", equal_pmt=emi)

# Lender financials
total_interest_income = emi_interest
cost_of_funds_vnd     = loan_vnd * (COST_FUNDS/100) * (tenor/12)
gross_spread_pct      = offered_rate - COST_FUNDS
net_spread_pct        = gross_spread_pct - risk_premium
revenue_net           = total_interest_income - expected_loss_base - cost_of_funds_vnd
risk_weight           = 0.75 if pd_val < 0.15 else (1.00 if pd_val < 0.30 else 1.50)
capital_req           = loan_vnd * risk_weight * CAPITAL_RT
raroc                 = (revenue_net / capital_req * 100) if capital_req > 0 else 0

# IFRS 9
stage1_prov = pd_val * LGD * loan_vnd
lifetime_pd  = 1 - (1 - pd_val) ** (tenor / 12)
stage2_prov  = lifetime_pd * LGD * loan_vnd
stage3_prov  = LGD * loan_vnd
active_stage = 1 if pd_val < 0.10 else (2 if pd_val < 0.30 else 3)

# Portfolio
PORT_N       = 100
port_income  = total_interest_income * PORT_N
port_el      = expected_loss_base    * PORT_N
port_capital = capital_req           * PORT_N
port_net     = revenue_net           * PORT_N

# Stress test
def stress_calc(inc, rate, ln):
    mr    = rate / 12 / 100
    t     = calc_repayment(ln, mr, tenor)
    p     = t["equal_payment"]
    pti_s = p / inc
    dti_s = (inc * 0.20 + p) / inc
    return pti_s, dti_s, p

stress_scenarios = [
    ("Base Case",               income_vnd,        offered_rate,     loan_vnd),
    ("Income –20%",             income_vnd * 0.80, offered_rate,     loan_vnd),
    ("Rate +3%",                income_vnd,        offered_rate + 3, loan_vnd),
    ("Income –20% + Rate +3%",  income_vnd * 0.80, offered_rate + 3, loan_vnd),
    ("Loan +20%",               income_vnd,        offered_rate,     loan_vnd * 1.20),
]
stress_results = []
base_pti_s, base_dti_s, base_pmt_s = stress_calc(income_vnd, offered_rate, loan_vnd)
for label, inc, rate, ln in stress_scenarios:
    pti_s, dti_s, pmt_s = stress_calc(inc, rate, ln)
    pti_ok  = pti_s <= 0.45
    dti_ok  = dti_s <= 0.55
    overall = "PASS" if (pti_ok and dti_ok) else ("REVIEW" if pti_s <= 0.55 else "FAIL")
    stress_results.append({
        "Scenario": label, "PTI": pti_s, "DTI": dti_s, "Pmt": pmt_s,
        "ΔPTI": pti_s - base_pti_s, "ΔPmt": pmt_s - base_pmt_s,
        "H_PTI": 0.45 - pti_s, "H_DTI": 0.55 - dti_s,
        "PTI OK": pti_ok, "DTI OK": dti_ok, "Overall": overall,
    })

# ─────────────────────────────────────────────────────────────────────────────
# M2: "What improves my offer" — pre-compute 3 scenarios
# ─────────────────────────────────────────────────────────────────────────────
def scenario_metrics(credit_sc, loan_sc, tenor_sc):
    """Re-run full scorecard + pricing for a scenario. Returns (rate, emi, pti, rate_delta, emi_delta, pti_delta)."""
    t_sc = calc_repayment(loan_sc, base_mrate, tenor_sc)
    pay  = max(t_sc["declining_first"], t_sc["equal_payment"])
    pti_ = pay / income_vnd
    dti_ = (existing_debt + pay) / income_vnd
    lti_ = loan_sc / income_vnd
    raw_, wtd_, tot_, ascore_ = build_scorecard(credit_sc, pti_, dti_, lti_, occupation, tenor_sc)
    pd_   = 1 / (1 + np.exp((ascore_ - 575) / 55))
    rp_, _  = get_risk_premium(pd_)
    rate_   = BASE_RATE + rp_
    mr_     = rate_ / 12 / 100
    t2_     = calc_repayment(loan_sc, mr_, tenor_sc)
    emi_    = t2_["equal_payment"]
    pti_f   = emi_ / income_vnd
    return rate_, emi_, pti_f

# Scenario A: credit score +80
sc_a_rate, sc_a_emi, sc_a_pti = scenario_metrics(min(credit + 80, 850), loan_vnd, tenor)
# Scenario B: loan amount –20%
sc_b_rate, sc_b_emi, sc_b_pti = scenario_metrics(credit, loan_vnd * 0.80, tenor)
# Scenario C: tenor +12 months (capped at 60)
sc_c_rate, sc_c_emi, sc_c_pti = scenario_metrics(credit, loan_vnd, min(tenor + 12, 60))


# ══════════════════════════════════════════════════════════════════════════════
#   BORROWER VIEW
# ══════════════════════════════════════════════════════════════════════════════
if is_borrower:

    st.markdown("""
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:20px;">
      <span style="font-size:28px;">🧍</span>
      <div>
        <div style="font-family:'Syne',sans-serif;font-size:18px;font-weight:800;color:#111827;">Your Loan Overview</div>
        <div style="font-size:12px;color:#6b7280;">Your offer, affordability, what you can change, and how it affects your deal.</div>
      </div>
    </div>""", unsafe_allow_html=True)

    # ═════════════════════════════════════════════════════════════════════════
    # M3 — REAL OFFER TERMS (leads the page — first thing a borrower sees)
    # ═════════════════════════════════════════════════════════════════════════
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">📄 Your Loan Offer Summary</div>', unsafe_allow_html=True)

    col_offer, col_key = st.columns([1.2, 1])

    with col_offer:
        st.markdown(f"""
        <table class="offer-table">
          <tr><td>Loan Requested</td>
              <td style="color:#111827;">{fmt_vnd(loan_vnd)}</td></tr>
          <tr class="fee-row"><td>Insurance Fee ({INSUR_FEE_PCT:.0%})</td>
              <td>− {fmt_vnd(insurance_fee)}</td></tr>
          <tr style="border-top:2px solid #e5e7eb;">
            <td style="font-weight:700;color:#111827;font-size:14px;">Net Cash You Receive</td>
            <td style="font-weight:800;color:#059669;font-size:16px;font-family:'Syne',sans-serif;">{fmt_vnd(net_disbursed)}</td>
          </tr>
          <tr><td style="padding-top:14px;">Interest Rate Offered</td>
              <td style="padding-top:14px;">{offered_rate:.0f}% per year</td></tr>
          <tr><td>Tenor</td><td>{tenor} months</td></tr>
          <tr><td>Total Amount to Repay (EMI)</td><td>{fmt_vnd(emi_total)}</td></tr>
          <tr class="fee-row"><td>Total Cost of Borrowing</td>
              <td>− {fmt_vnd(total_cost_borr)}</td></tr>
          <tr><td>Estimated First Payment Due</td><td>Month 1</td></tr>
          <tr><td>Estimated Final Payment Due</td><td>Month {tenor}</td></tr>
        </table>
        """, unsafe_allow_html=True)

    with col_key:
        st.markdown(f"""
        <div style="background:#f8fafc;border-radius:12px;padding:16px 18px;border:1px solid #e2e8f0;">
          <div style="font-size:11px;color:#6b7280;font-weight:600;text-transform:uppercase;letter-spacing:0.5px;margin-bottom:10px;">Key Numbers</div>
          <div style="margin-bottom:12px;">
            <div style="font-size:11px;color:#9ca3af;">You apply for</div>
            <div style="font-family:'Syne',sans-serif;font-size:20px;font-weight:800;color:#111827;">{fmt_vnd(loan_vnd)}</div>
          </div>
          <div style="margin-bottom:12px;">
            <div style="font-size:11px;color:#9ca3af;">You actually receive</div>
            <div style="font-family:'Syne',sans-serif;font-size:20px;font-weight:800;color:#059669;">{fmt_vnd(net_disbursed)}</div>
          </div>
          <div style="margin-bottom:12px;">
            <div style="font-size:11px;color:#9ca3af;">You pay back in total (EMI)</div>
            <div style="font-family:'Syne',sans-serif;font-size:20px;font-weight:800;color:#dc2626;">{fmt_vnd(emi_total)}</div>
          </div>
          <div>
            <div style="font-size:11px;color:#9ca3af;">Cost of this loan to you</div>
            <div style="font-family:'Syne',sans-serif;font-size:20px;font-weight:800;color:#d97706;">{fmt_vnd(total_cost_borr)}</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # ═════════════════════════════════════════════════════════════════════════
    # M4 — APPLICATION STATUS (replaces approval % bar)
    # ═════════════════════════════════════════════════════════════════════════
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">📊 Application Status</div>', unsafe_allow_html=True)

    # Status label
    if a_score >= 620:
        status_cls, status_icon, status_text = "status-likely", "●", "LIKELY APPROVABLE"
        status_desc = "Your application is within our standard approval range."
    elif a_score >= 520:
        status_cls, status_icon, status_text = "status-borderline", "◐", "BORDERLINE"
        status_desc = "Your application is on the boundary. Small improvements can make the difference."
    else:
        status_cls, status_icon, status_text = "status-unlikely", "○", "UNLIKELY TO APPROVE"
        status_desc = "Your application currently falls below our minimum scoring threshold."

    st.markdown(
        f'<div class="status-badge {status_cls}">'
        f'<span style="font-size:18px;">{status_icon}</span> {status_text}'
        f'</div>'
        f'<div style="font-size:13px;color:#6b7280;margin-bottom:16px;">{status_desc}</div>',
        unsafe_allow_html=True)

    # Top 2 strengths + main concern + best action
    factor_names = [f[0] for f in SCORECARD_FACTORS]
    sorted_by_score  = sorted(enumerate(raw_scores), key=lambda x: x[1], reverse=True)
    strengths        = [(factor_names[i], raw_scores[i]) for i, _ in sorted_by_score[:2]]
    sorted_asc       = sorted(enumerate(raw_scores), key=lambda x: x[1])
    # Find lowest CONTROLLABLE factor first, else lowest overall
    concern_idx = None
    for i, _ in sorted_asc:
        if factor_names[i] in FACTOR_CONTROLLABLE:
            concern_idx = i; break
    if concern_idx is None:
        concern_idx = sorted_asc[0][0]
    concern_name  = factor_names[concern_idx]
    concern_score = raw_scores[concern_idx]
    concern_hint  = FACTOR_CONTROLLABLE.get(concern_name, "This factor is harder to change quickly.")

    # Best next action
    if emi_pti > 0.45:
        best_action = f"Reduce your loan amount to ~{fmt_m(rec_loan)} to bring your payment within the affordable range."
    elif credit < 580:
        best_action = "Focus on improving your credit score — this has the highest weight in the scoring model (30%)."
    elif lti > 10:
        best_action = f"Your loan-to-income ratio is high ({lti:.1f}×). Reducing the loan amount will improve your score most."
    else:
        best_action = "Your application is close to approval. Small reductions in loan amount or tenor can push it over the threshold."

    sa, sb = st.columns(2)
    with sa:
        st.markdown(
            f'<div style="background:#f0fdf4;border-radius:10px;padding:14px 16px;border-left:3px solid #4ade80;">'
            f'<div style="font-size:11px;color:#6b7280;font-weight:600;margin-bottom:6px;">✦ MAIN STRENGTHS</div>'
            f'<div style="font-size:13px;color:#065f46;font-weight:600;">{strengths[0][0]}</div>'
            f'<div style="font-size:11px;color:#6b7280;margin-bottom:6px;">Score: {strengths[0][1]:.0f}/100</div>'
            f'<div style="font-size:13px;color:#065f46;font-weight:600;">{strengths[1][0]}</div>'
            f'<div style="font-size:11px;color:#6b7280;">Score: {strengths[1][1]:.0f}/100</div>'
            f'</div>', unsafe_allow_html=True)
    with sb:
        st.markdown(
            f'<div style="background:#fff7ed;border-radius:10px;padding:14px 16px;border-left:3px solid #f97316;">'
            f'<div style="font-size:11px;color:#6b7280;font-weight:600;margin-bottom:6px;">⚠ MAIN CONCERN</div>'
            f'<div style="font-size:13px;color:#9a3412;font-weight:600;">{concern_name}</div>'
            f'<div style="font-size:11px;color:#6b7280;margin-bottom:8px;">Score: {concern_score:.0f}/100</div>'
            f'<div style="font-size:12px;color:#7c2d12;">{concern_hint}</div>'
            f'</div>', unsafe_allow_html=True)

    st.markdown(
        f'<div style="margin-top:12px;padding:10px 14px;background:#eff6ff;border-radius:10px;'
        f'border-left:3px solid #3b82f6;font-size:13px;color:#1e40af;">'
        f'<strong>Best next action:</strong> {best_action}</div>',
        unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # ═════════════════════════════════════════════════════════════════════════
    # AFFORDABILITY (unchanged from v2)
    # ═════════════════════════════════════════════════════════════════════════
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">💰 Can You Afford This Loan?</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        dec_status, dec_chip, dec_icon = affordability_status(dec_pti)
        st.markdown("**Method 1 — Fixed Principal, Declining Interest**")
        st.markdown(f'<span class="chip {dec_chip}">{dec_icon} {dec_status}</span>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        m1,m2 = st.columns(2)
        m1.metric("First Payment", fmt_vnd(dec_first),
                  help="Highest payment — decreases every month as your principal falls.")
        m2.metric("Last Payment",  fmt_vnd(dec_last),
                  help="Lowest payment in the very last month.")
        m3,m4 = st.columns(2)
        m3.metric("Income used",   f"{dec_pti:.0%}", help="% of income to first payment (PTI).")
        m4.metric("Total Interest",fmt_vnd(dec_interest))
        shock = dec_first - dec_last
        st.caption(f"⚡ First payment is **{fmt_vnd(shock)} higher** than last — budget for month 1.")
        st.caption(f"{1-dec_int_share:.0%} principal · {dec_int_share:.0%} interest of total repayment.")

    with col2:
        emi_status, emi_chip, emi_icon = affordability_status(emi_pti)
        st.markdown("**Method 2 — Equal Monthly Installment (EMI)**")
        st.markdown(f'<span class="chip {emi_chip}">{emi_icon} {emi_status}</span>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        m1,m2 = st.columns(2)
        m1.metric("Monthly Payment", fmt_vnd(emi),
                  help="Fixed every month. Never changes.")
        m2.metric("Total Repayment", fmt_vnd(emi_total))
        m3,m4 = st.columns(2)
        m3.metric("Income used",     f"{emi_pti:.0%}", help="% of income used each month (PTI).")
        m4.metric("Total Interest",  fmt_vnd(emi_interest))
        st.caption("Same payment every month — easier to budget around.")
        st.caption(f"{1-emi_int_share:.0%} principal · {emi_int_share:.0%} interest of total repayment.")

    interest_saving = emi_interest - dec_interest
    if interest_saving > 0:
        st.info(
            f"**💡 Which method suits you?** Method 1 saves **{fmt_vnd(interest_saving)}** total interest "
            f"but first payment is **{fmt_vnd(dec_first-emi)} higher**. "
            f"**Method 1** → stable income, want to pay less overall. "
            f"**Method 2** → need the same fixed amount every month."
        )

    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    # Remaining income
    rem_dec = income_vnd - dec_first - existing_debt
    rem_emi = income_vnd - emi       - existing_debt
    living_floor = 5_000_000
    def rem_class(r): return "" if r>=living_floor*1.5 else ("warn" if r>=living_floor else "danger")
    def rem_label(r):
        if r>=living_floor*1.5: return "✅","Comfortable"
        if r>=living_floor:     return "⚠️","Tight"
        return "🚨","Very Tight"

    st.markdown("**Money left in your pocket each month after this loan:**")
    ra,rb = st.columns(2)
    for col, rem, label_top in [(ra, rem_dec, "Method 1 · First Month"), (rb, rem_emi, "Method 2 · Every Month")]:
        icon, lbl = rem_label(rem)
        col.markdown(
            f'<div class="rem-box {rem_class(rem)}">'
            f'<div style="font-size:11px;color:#6b7280;margin-bottom:4px;">{label_top}</div>'
            f'<div style="font-family:Syne,sans-serif;font-size:24px;font-weight:800;color:#111827;">{fmt_vnd(rem)}</div>'
            f'<div style="font-size:12px;margin-top:5px;">{icon} {lbl}</div>'
            f'<div style="font-size:11px;color:#6b7280;margin-top:3px;">'
            f'{fmt_vnd(income_vnd)} − payment − {fmt_vnd(existing_debt)} existing obligations'
            f'</div></div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # ═════════════════════════════════════════════════════════════════════════
    # M1 — EARLY REPAYMENT SIMULATOR
    # ═════════════════════════════════════════════════════════════════════════
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">⚡ Early Repayment Simulator</div>', unsafe_allow_html=True)
    st.caption("What if you paid extra each month on top of your EMI? See how many months and how much interest you save.")

    max_extra = max(int(income_vnd * 0.20 / 1_000_000), 1)
    extra_m   = st.slider(
        "Extra monthly payment on top of EMI (Million VND)",
        min_value=0, max_value=max_extra, value=0, step=1, key="extra_repay")
    extra_vnd = extra_m * 1_000_000

    base_months, base_int = early_repay(loan_vnd, monthly_rate, tenor, 0,         emi)
    new_months,  new_int  = early_repay(loan_vnd, monthly_rate, tenor, extra_vnd, emi)

    months_saved = base_months - new_months
    int_saved    = base_int    - new_int

    e1,e2,e3,e4 = st.columns(4)
    e1.metric("Standard Payoff",  f"{base_months} months")
    e2.metric("New Payoff",       f"{new_months} months",
              delta=f"-{months_saved} months" if months_saved>0 else "No change",
              delta_color="inverse" if months_saved>0 else "off")
    e3.metric("Interest Saved",   fmt_vnd(int_saved) if int_saved>0 else "—")
    e4.metric("Extra Per Month",  fmt_vnd(extra_vnd) if extra_vnd>0 else "—")

    if extra_vnd > 0 and months_saved > 0:
        total_extra_paid = extra_vnd * new_months
        roi_extra = (int_saved / total_extra_paid * 100) if total_extra_paid > 0 else 0
        st.success(
            f"By paying an extra **{fmt_vnd(extra_vnd)}/month**, you finish **{months_saved} months early** "
            f"and save **{fmt_vnd(int_saved)}** in interest. "
            f"That's a {roi_extra:.0f}% return on your extra payments — better than most savings accounts."
        )
    elif extra_vnd > 0:
        st.info("At this amount, the payoff timing is the same. Try increasing the extra payment.")
    else:
        st.info("Drag the slider to see how extra monthly payments shorten your loan and cut interest costs.")
    st.markdown('</div>', unsafe_allow_html=True)

    # ═════════════════════════════════════════════════════════════════════════
    # M2 — WHAT IMPROVES MY OFFER
    # ═════════════════════════════════════════════════════════════════════════
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">🎯 What Improves My Offer?</div>', unsafe_allow_html=True)
    st.caption("See exactly how each action changes your rate, monthly payment, and affordability.")

    def delta_color_rate(d): return "delta-good" if d<0 else ("delta-warn" if d==0 else "delta-bad")
    def delta_color_emi(d):  return "delta-good" if d<0 else ("delta-warn" if d==0 else "delta-bad")
    def delta_color_pti(d):  return "delta-good" if d<0 else ("delta-warn" if d==0 else "delta-bad")

    def delta_str(val, fmt=".0%"):
        return f"+{val:{fmt}}" if val > 0 else f"{val:{fmt}}"

    rows_m2 = [
        (
            f"Credit score +80 pts → {min(credit+80,850)}",
            f"{sc_a_rate:.0f}%",
            delta_str(sc_a_rate - offered_rate, ".0f") + "%",
            delta_color_rate(sc_a_rate - offered_rate),
            fmt_vnd(sc_a_emi),
            fmt_vnd(sc_a_emi - emi),
            delta_color_emi(sc_a_emi - emi),
            f"{sc_a_pti:.0%}",
            delta_str(sc_a_pti - emi_pti),
            delta_color_pti(sc_a_pti - emi_pti),
        ),
        (
            f"Loan –20% → {fmt_m(loan_vnd*0.80)}",
            f"{sc_b_rate:.0f}%",
            delta_str(sc_b_rate - offered_rate, ".0f") + "%",
            delta_color_rate(sc_b_rate - offered_rate),
            fmt_vnd(sc_b_emi),
            fmt_vnd(sc_b_emi - emi),
            delta_color_emi(sc_b_emi - emi),
            f"{sc_b_pti:.0%}",
            delta_str(sc_b_pti - emi_pti),
            delta_color_pti(sc_b_pti - emi_pti),
        ),
        (
            f"Tenor +12 months → {min(tenor+12,60)} months",
            f"{sc_c_rate:.0f}%",
            delta_str(sc_c_rate - offered_rate, ".0f") + "%",
            delta_color_rate(sc_c_rate - offered_rate),
            fmt_vnd(sc_c_emi),
            fmt_vnd(sc_c_emi - emi),
            delta_color_emi(sc_c_emi - emi),
            f"{sc_c_pti:.0%}",
            delta_str(sc_c_pti - emi_pti),
            delta_color_pti(sc_c_pti - emi_pti),
        ),
    ]

    rows_html_m2 = ""
    for (action, rate_new, rate_d, rate_cls,
         emi_new, emi_d, emi_cls,
         pti_new, pti_d, pti_cls) in rows_m2:
        rows_html_m2 += f"""<tr>
          <td style="font-weight:500">{action}</td>
          <td>{rate_new} <span class="{rate_cls}" style="font-size:11px;">({rate_d})</span></td>
          <td>{emi_new} <span class="{emi_cls}" style="font-size:11px;">({emi_d})</span></td>
          <td>{pti_new} <span class="{pti_cls}" style="font-size:11px;">({pti_d})</span></td>
        </tr>"""

    # current row
    current_row = f"""<tr style="background:#f8fafc;font-weight:600;">
      <td>Current application</td>
      <td>{offered_rate:.0f}%</td>
      <td>{fmt_vnd(emi)}</td>
      <td>{emi_pti:.0%}</td>
    </tr>"""

    st.markdown(f"""
    <table class="scenario-table">
      <thead><tr>
        <th>Action</th>
        <th>Offered Rate</th>
        <th>Monthly EMI</th>
        <th>Income Used (PTI)</th>
      </tr></thead>
      <tbody>
        {current_row}
        {rows_html_m2}
      </tbody>
    </table>""", unsafe_allow_html=True)

    # Best action callout
    best_scenario_emi = min(sc_a_emi, sc_b_emi, sc_c_emi)
    best_label = (
        f"credit score +80 pts" if best_scenario_emi == sc_a_emi else
        f"loan –20%" if best_scenario_emi == sc_b_emi else
        f"tenor +12 months"
    )
    st.caption(f"💡 Biggest EMI reduction comes from: **{best_label}**. Note: extending tenor reduces your monthly payment but increases total interest paid.")
    st.markdown('</div>', unsafe_allow_html=True)

    # ═════════════════════════════════════════════════════════════════════════
    # IMPROVEMENT PLAN (from v2 — unchanged)
    # ═════════════════════════════════════════════════════════════════════════
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">📈 Score Breakdown — What To Change First</div>', unsafe_allow_html=True)

    drags       = sorted(enumerate(raw_scores), key=lambda x: x[1])[:2]
    drag_labels = [factor_names[i] for i, _ in drags]
    st.markdown(
        f'<div style="margin:0 0 14px;padding:10px 14px;background:#fef9c3;border-radius:10px;'
        f'border-left:3px solid #f59e0b;font-size:13px;color:#78350f;">'
        f'<strong>Biggest score drags:</strong> {drag_labels[0]} · {drag_labels[1]}.</div>',
        unsafe_allow_html=True)

    for i, (fname, fwt) in enumerate(SCORECARD_FACTORS):
        r     = raw_scores[i]
        color = "#4ade80" if r>=70 else ("#fbbf24" if r>=40 else "#f87171")
        tc    = "#059669" if r>=70 else ("#d97706" if r>=40 else "#dc2626")
        is_ctrl = fname in FACTOR_CONTROLLABLE
        tag   = '<span style="font-size:11px;color:#6366f1;font-weight:600;">🔧 Improvable</span>' if is_ctrl \
                else '<span style="font-size:11px;color:#9ca3af;">📌 Fixed</span>'
        hint  = FACTOR_CONTROLLABLE.get(fname, "")
        st.markdown(
            f'<div class="factor-row">'
            f'<div style="width:145px;color:#374151;">{fname}</div>'
            f'<div style="flex:1;height:7px;background:#e5e7eb;border-radius:999px;overflow:hidden;">'
            f'<div style="width:{r:.0f}%;height:100%;background:{color};border-radius:999px;"></div></div>'
            f'<div style="width:36px;text-align:right;font-weight:700;color:{tc};">{r:.0f}</div>'
            f'<div style="width:110px;text-align:right;">{tag}</div>'
            f'</div>'
            + (f'<div style="font-size:11px;color:#6b7280;padding:2px 0 6px 145px;">{hint}</div>' if hint else ""),
            unsafe_allow_html=True)

    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    if rec_loan < loan_vnd * 0.98:
        st.info(
            f"**Recommended safer loan: {fmt_m(rec_loan)}** (you requested {fmt_m(loan_vnd)}) — "
            f"keeps payment at **30% of income**, the standard comfort ceiling."
        )
        r1,r2,r3 = st.columns(3)
        r1.metric("Recommended Loan",      fmt_vnd(rec_loan))
        r2.metric("Method 1 First Pmt",    fmt_vnd(rec_dec_first),
                  delta=f"-{fmt_vnd(dec_first-rec_dec_first)}", delta_color="inverse")
        r3.metric("EMI at Recommended",    fmt_vnd(rec_emi_pay),
                  delta=f"-{fmt_vnd(emi-rec_emi_pay)}",         delta_color="inverse")
        safe_tenor = None
        for t in range(tenor, 61, 3):
            t_emi = loan_vnd * monthly_rate / (1-(1+monthly_rate)**(-t))
            if t_emi / income_vnd <= 0.30:
                safe_tenor = t; break
        if safe_tenor and safe_tenor != tenor:
            ext_emi = loan_vnd * monthly_rate / (1-(1+monthly_rate)**(-safe_tenor))
            ext_int = ext_emi * safe_tenor - loan_vnd
            st.success(
                f"**Or extend tenor {tenor} → {safe_tenor} months.** "
                f"EMI: {fmt_vnd(emi)} → {fmt_vnd(ext_emi)} · PTI: {emi_pti:.0%} → {ext_emi/income_vnd:.0%} ✓ "
                f"(trade-off: total interest rises to {fmt_vnd(ext_int)})."
            )
    else:
        st.success("✅ Your loan is within a safe affordability range.")

    income_needed = dec_first / 0.30
    if income_needed > income_vnd:
        st.warning(
            f"**Income gap:** PTI ≤ 30% under Method 1 requires monthly income of **{fmt_m(income_needed)}**. "
            f"You declared **{fmt_m(income_vnd)}**. Consider documented secondary income."
        )
    st.markdown('</div>', unsafe_allow_html=True)

    # Amortization + chart (expanders)
    with st.expander("📊 Full Amortization Schedule", expanded=False):
        mc = st.radio("Method", ["Method 1 — Declining", "Method 2 — EMI"],
                      horizontal=True, key="borrow_amort")
        df_show = df_dec if "1" in mc else df_emi
        df_disp = df_show.copy()
        for c in ["Opening Balance","Principal","Interest","Payment","Closing Balance"]:
            df_disp[c] = df_disp[c].apply(fmt_vnd)
        rows_html = "".join(
            f"<tr><td>{int(r['Month'])}</td><td>{r['Opening Balance']}</td>"
            f"<td>{r['Principal']}</td><td>{r['Interest']}</td>"
            f"<td>{r['Payment']}</td><td>{r['Closing Balance']}</td></tr>"
            for _, r in df_disp.iterrows())
        st.markdown(
            f'<div style="overflow-x:auto;max-height:340px;overflow-y:auto;">'
            f'<table class="amort-table"><thead><tr>'
            f'<th>Month</th><th>Opening</th><th>Principal</th>'
            f'<th>Interest</th><th>Payment</th><th>Closing</th>'
            f'</tr></thead><tbody>{rows_html}</tbody></table></div>',
            unsafe_allow_html=True)

    with st.expander("📈 Loan Balance Over Time", expanded=False):
        chart_df = pd.DataFrame({
            "Method 1 — Declining (M)": df_dec["Closing Balance"]/1_000_000,
            "Method 2 — EMI (M)":       df_emi["Closing Balance"]/1_000_000,
        })
        st.line_chart(chart_df)

    st.caption("⚠️ Indicative only. Not an official credit offer.")


# ══════════════════════════════════════════════════════════════════════════════
#   LENDER VIEW
# ══════════════════════════════════════════════════════════════════════════════
else:

    st.markdown("""
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:20px;">
      <span style="font-size:28px;">🏦</span>
      <div>
        <div style="font-family:'Syne',sans-serif;font-size:18px;font-weight:800;color:#111827;">Credit Decision Engine</div>
        <div style="font-size:12px;color:#6b7280;">Scorecard · Policy · Pricing · RAROC · Governance · IFRS 9 · Stress · Portfolio</div>
      </div>
    </div>""", unsafe_allow_html=True)

    left, right = st.columns([1.1, 1])

    # ─────────────────────────────────────────────────────────────────────────
    # LEFT — Decision, Scorecard, Policy, Rationale, M5 Governance
    # ─────────────────────────────────────────────────────────────────────────
    with left:

        if decision == "APPROVE":
            badge_html = '<span class="badge badge-green" style="font-size:13px;padding:5px 14px;">✓ APPROVED</span>'
        elif decision == "CONDITIONAL":
            badge_html = '<span class="badge badge-yellow" style="font-size:13px;padding:5px 14px;">~ CONDITIONAL</span>'
        else:
            badge_html = '<span class="badge badge-red" style="font-size:13px;padding:5px 14px;">✗ REJECTED</span>'

        st.markdown(f"""
        <div class="card-dark" style="display:flex;align-items:center;justify-content:space-between;">
          <div>
            <div style="font-size:11px;color:#64748b;font-weight:600;letter-spacing:1px;text-transform:uppercase;margin-bottom:6px;">Decision</div>
            <div style="font-family:'Syne',sans-serif;font-size:28px;font-weight:800;color:#f8fafc;">A-Score: {a_score}</div>
            <div style="font-size:12px;color:#94a3b8;margin-top:4px;">≥620 Approve · 520–619 Conditional · &lt;520 Reject</div>
          </div>
          <div>{badge_html}</div>
        </div>""", unsafe_allow_html=True)

        # Scorecard
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="card-title">📋 Application Scorecard</div>', unsafe_allow_html=True)
        factor_names_l   = [f[0] for f in SCORECARD_FACTORS]
        factor_weights_l = [f[1] for f in SCORECARD_FACTORS]
        rows_sc = ""
        for i,(fname,fweight) in enumerate(zip(factor_names_l, factor_weights_l)):
            raw = raw_scores[i]; wt = weighted_scores[i]
            bc  = "#4ade80" if raw>=70 else ("#fbbf24" if raw>=40 else "#f87171")
            rows_sc += (
                f"<tr><td>{fname}</td><td style='text-align:center'>{fweight:.0%}</td>"
                f"<td><div class='sc-bar-track'><div class='sc-bar' style='width:{raw:.0f}%;background:{bc};'></div></div></td>"
                f"<td style='text-align:center;font-weight:600'>{raw:.0f}</td>"
                f"<td style='text-align:center;color:#6366f1;font-weight:600'>{wt:.1f}</td></tr>"
            )
        st.markdown(f"""
        <table class="sc-table">
          <thead><tr>
            <th>Factor</th><th style="text-align:center">Weight</th>
            <th>Score (0–100)</th><th style="text-align:center">Raw</th>
            <th style="text-align:center">Contribution</th>
          </tr></thead>
          <tbody>{rows_sc}</tbody>
          <tfoot><tr>
            <td colspan="4" style="font-weight:700;padding:10px;border-top:2px solid #e5e7eb;">Total Weighted Score</td>
            <td style="text-align:center;font-weight:800;font-size:15px;color:#6366f1;border-top:2px solid #e5e7eb;">{total_score:.1f}</td>
          </tr></tfoot>
        </table>""", unsafe_allow_html=True)
        st.caption(f"A-Score = 300 + ({total_score:.1f}/100) × 550 = **{a_score}**")
        st.markdown('</div>', unsafe_allow_html=True)

        # Policy checklist
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="card-title">📋 Policy Checklist</div>', unsafe_allow_html=True)
        checks = [
            ("A-Score ≥ 520",           a_score >= 520,                    f"Score: {a_score}"),
            ("PTI ≤ 45%",               emi_pti <= 0.45,                   f"EMI PTI: {emi_pti:.0%}  ·  headroom {0.45-emi_pti:+.0%}"),
            ("DTI ≤ 55%",               emi_dti <= 0.55,                   f"EMI DTI: {emi_dti:.0%}  ·  headroom {0.55-emi_dti:+.0%}"),
            ("PD < 50%",                pd_val < 0.50,                     f"PD: {pd_val:.1%}"),
            ("LTI ≤ 12×",               lti <= 12,                         f"LTI: {lti:.1f}×"),
            ("Occupation not excluded",  occupation not in ["Unemployed"],  f"{occupation}"),
        ]
        policy_fail = any(not ok for _, ok, _ in checks)
        for label, passing, detail in checks:
            icon  = "✅" if passing else "❌"
            color = "#059669" if passing else "#dc2626"
            st.markdown(
                f'<div style="display:flex;justify-content:space-between;padding:7px 0;'
                f'border-bottom:1px solid #f1f5f9;font-size:13px;">'
                f'<span>{icon} {label}</span>'
                f'<span style="color:{color};font-weight:600;font-size:12px;">{detail}</span></div>',
                unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # Conditional conditions
        if decision == "CONDITIONAL":
            st.markdown('<div class="card" style="border:1.5px solid #fde68a;">', unsafe_allow_html=True)
            st.markdown('<div class="card-title">⚠️ Conditions for Approval</div>', unsafe_allow_html=True)
            conds = []
            if emi_pti > 0.35:
                conds.append(f"Cap approved loan at **{fmt_m(rec_loan)}** to bring PTI within comfort range.")
            if occupation in ["Self-employed","Driver","Sales","Business Owner"]:
                conds.append("Require 3 months bank statements and latest tax return / income proof.")
            if credit < 600:
                conds.append("Require a creditworthy guarantor or co-borrower.")
            if lti > 8:
                conds.append(f"LTI {lti:.1f}× is elevated — consider collateral or shorter tenor.")
            conds.append("Annual income re-verification at 12-month anniversary.")
            for c in conds:
                st.markdown(f"- {c}")
            st.markdown('</div>', unsafe_allow_html=True)

        # Decision rationale
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="card-title">🧠 Decision Rationale</div>', unsafe_allow_html=True)
        reasons = []
        if a_score >= 620:   reasons.append(("✓","#059669",f"A-Score {a_score} exceeds approval threshold of 620."))
        elif a_score >= 520: reasons.append(("~","#d97706",f"A-Score {a_score} in conditional band (520–619)."))
        else:                reasons.append(("✗","#dc2626",f"A-Score {a_score} below minimum threshold of 520."))
        if emi_pti > 0.45:   reasons.append(("✗","#dc2626",f"PTI {emi_pti:.0%} exceeds 45% — repayment pressure."))
        elif emi_pti > 0.30: reasons.append(("~","#d97706",f"PTI {emi_pti:.0%} above 30% comfort level but within policy."))
        else:                reasons.append(("✓","#059669",f"PTI {emi_pti:.0%} within healthy range."))
        if occupation in ["Student","Unemployed"]:
            reasons.append(("✗","#dc2626",f"Occupation '{occupation}' requires additional income verification."))
        if pd_val >= 0.30:
            reasons.append(("✗","#dc2626",f"PD {pd_val:.1%} in >30% band — highest risk pricing tier."))
        for icon,color,text in reasons:
            st.markdown(
                f'<div style="padding:6px 0;border-bottom:1px solid #f1f5f9;font-size:13px;">'
                f'<span style="color:{color};font-weight:700;">{icon}</span> {text}</div>',
                unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # ═════════════════════════════════════════════════════════════════════
        # M5 — OVERRIDE / GOVERNANCE BLOCK
        # ═════════════════════════════════════════════════════════════════════
        st.markdown('<div class="card-dark">', unsafe_allow_html=True)
        st.markdown('<div class="card-title">🏛️ Approval Authority & Governance</div>', unsafe_allow_html=True)

        # Determine authority level
        if a_score >= 620 and not policy_fail:
            authority     = "Auto-Approve"
            auth_desc     = "System-approved. No manual review required."
            just_required = "No"
            just_detail   = "All policy checks pass and score exceeds auto-approve threshold."
            floor_active  = False
        elif a_score >= 560 and emi_pti <= 0.40 and not policy_fail:
            authority     = "Branch Manager"
            auth_desc     = "Branch manager sign-off required."
            just_required = "Yes"
            just_detail   = f"A-Score in 560–619 band. Document PTI ({emi_pti:.0%}) and income source."
            floor_active  = False
        elif a_score >= 520 and emi_pti <= 0.45:
            authority     = "Credit Committee"
            auth_desc     = "Credit committee review required before disbursement."
            just_required = "Yes"
            just_detail   = f"A-Score in 520–559 band or PTI between 40–45%. State LTI ({lti:.1f}×) and PTI concerns."
            floor_active  = True
        elif policy_fail:
            authority     = "Policy Exception"
            auth_desc     = "One or more policy checks failed. Exception approval required."
            just_required = "Yes — Policy Exception"
            just_detail   = "Document all failed policy items. Senior credit officer sign-off required."
            floor_active  = True
        else:
            authority     = "Decline"
            auth_desc     = "Application does not meet minimum credit criteria."
            just_required = "N/A"
            just_detail   = "A-Score below 520 or PD > 50%. No override path available at standard terms."
            floor_active  = False

        # Authority table
        auth_levels = [
            ("Auto-Approve",    "A-Score ≥ 620, all policy checks pass"),
            ("Branch Manager",  "A-Score 560–619, PTI ≤ 40%"),
            ("Credit Committee","A-Score 520–559, or PTI 40–45%"),
            ("Policy Exception","Any failed policy check"),
            ("Decline",         "A-Score < 520, or PD > 50%"),
        ]
        gov_rows = ""
        for lvl, crit in auth_levels:
            is_active_row = (lvl == authority)
            cls = "gov-active" if is_active_row else ""
            marker = "◉ " if is_active_row else "○ "
            gov_rows += f'<tr class="{cls}"><td>{marker}{lvl}</td><td style="color:#94a3b8;font-size:12px;">{crit}</td></tr>'

        st.markdown(f"""
        <table class="gov-table">
          <tbody>{gov_rows}</tbody>
        </table>""", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        just_color = "#f87171" if just_required.startswith("Yes") else "#4ade80"
        floor_color = "#f87171" if floor_active else "#4ade80"
        floor_text  = f"Yes — minimum offered rate {BASE_RATE + 8:.0f}% (high-risk floor)" if floor_active else "N/A"

        st.markdown(
            f'<div style="display:flex;flex-direction:column;gap:8px;">'
            f'<div style="font-size:12px;color:#64748b;">'
            f'Justification required: <strong style="color:{just_color};">{just_required}</strong>'
            f'<span style="color:#475569;"> — {just_detail}</span></div>'
            f'<div style="font-size:12px;color:#64748b;">'
            f'Pricing floor: <strong style="color:{floor_color};">{floor_text}</strong></div>'
            f'</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ─────────────────────────────────────────────────────────────────────────
    # RIGHT — Risk metrics, Pricing waterfall, RAROC, EL
    # ─────────────────────────────────────────────────────────────────────────
    with right:

        # Risk metrics
        st.markdown('<div class="card-dark">', unsafe_allow_html=True)
        st.markdown('<div class="card-title" style="color:#f8fafc;">📊 Risk Metrics</div>', unsafe_allow_html=True)
        r1,r2,r3 = st.columns(3)
        r1.metric("PTI",    f"{emi_pti:.0%}", help="Payment-to-Income (EMI)")
        r2.metric("DTI",    f"{emi_dti:.0%}", help="Debt-to-Income (EMI, incl. estimated obligations)")
        r3.metric("LTI",    f"{lti:.1f}×",    help="Loan-to-Income ratio")
        r4,r5,r6 = st.columns(3)
        r4.metric("A-Score",a_score,           help="Application score (300–850)")
        r5.metric("PD",     f"{pd_val:.1%}",   help="Probability of Default")
        r6.metric("PD Band",pd_band,            help="Pricing tier")
        st.progress(risk_composite,
                    text=f"Risk composite {int(risk_composite*1000)}/1000")
        st.markdown('</div>', unsafe_allow_html=True)

        # Pricing waterfall
        st.markdown('<div class="card-dark">', unsafe_allow_html=True)
        st.markdown('<div class="card-title" style="color:#f8fafc;">💰 Pricing Waterfall</div>', unsafe_allow_html=True)
        wfall_rows = [
            ("Base Product Rate",        f"+{BASE_RATE:.0f}%",          "#94a3b8", False),
            ("Risk Premium (PD band)",   f"+{risk_premium:.0f}%",       "#f87171", False),
            ("Offered Rate to Borrower", f"= {offered_rate:.0f}%",      "#4ade80", True),
            ("Cost of Funds",            f"−{COST_FUNDS:.0f}%",         "#f87171", False),
            ("Gross Spread",             f"= {gross_spread_pct:.0f}%",  "#60a5fa", True),
            ("EL Proxy (risk premium)",  f"−{risk_premium:.0f}%",       "#f87171", False),
            ("Net Spread (pre-OpEx)",    f"≈ {net_spread_pct:.0f}%",    "#a78bfa", True),
        ]
        for label, val, color, is_total in wfall_rows:
            bold = "font-weight:700;" if is_total else ""
            bg   = "background:#1e293b;border-radius:6px;padding:2px 6px;" if is_total else ""
            st.markdown(
                f'<div class="wfall {"total-row" if is_total else ""}">'
                f'<span style="color:#94a3b8;font-size:13px;{bold}">{label}</span>'
                f'<span class="wfall-val" style="color:{color};{bg}">{val}</span></div>',
                unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # RAROC
        raroc_color = "#4ade80" if raroc>15 else ("#fbbf24" if raroc>5 else "#f87171")
        raroc_label = "Strong" if raroc>15 else ("Marginal" if raroc>5 else "Value-Destructive")
        st.markdown('<div class="card-dark">', unsafe_allow_html=True)
        st.markdown('<div class="card-title" style="color:#f8fafc;">📐 RAROC</div>', unsafe_allow_html=True)
        ra1,ra2,ra3 = st.columns(3)
        ra1.metric("Interest Income",   fmt_vnd(total_interest_income))
        ra2.metric("Expected Loss",     fmt_vnd(expected_loss_base))
        ra3.metric("Cost of Funds",     fmt_vnd(cost_of_funds_vnd))
        rb1,rb2,rb3 = st.columns(3)
        rb1.metric("Net Revenue",       fmt_vnd(revenue_net))
        rb2.metric("Economic Capital",  fmt_vnd(capital_req),
                   help=f"EAD × {risk_weight:.0%} risk weight × {CAPITAL_RT:.0%} capital ratio")
        rb3.metric("RAROC",             f"{raroc:.1f}%")
        st.markdown(
            f'<div style="margin-top:8px;padding:10px 14px;background:#1e293b;border-radius:10px;">'
            f'<span style="font-size:12px;color:#64748b;">Assessment: </span>'
            f'<span style="font-size:14px;font-weight:700;color:{raroc_color};">{raroc_label}</span>'
            f'<span style="font-size:11px;color:#475569;margin-left:8px;">'
            f'Risk weight {risk_weight:.0%} · Capital {fmt_vnd(capital_req)} · Hurdle ~15%</span></div>',
            unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # EL
        st.markdown('<div class="card-dark">', unsafe_allow_html=True)
        st.markdown('<div class="card-title" style="color:#f8fafc;">📉 Expected Loss</div>', unsafe_allow_html=True)
        if pd_val < 0.20:   st.success("🟢 Low Credit Risk")
        elif pd_val < 0.50: st.warning("🟡 Medium Credit Risk")
        else:               st.error("🔴 High Credit Risk")
        e1,e2,e3 = st.columns(3)
        e1.metric("PD",  f"{pd_val:.1%}")
        e2.metric("LGD", "60%")
        e3.metric("EAD", fmt_vnd(loan_vnd))
        st.metric("Expected Loss", fmt_vnd(expected_loss_base))
        st.caption(f"EL = {pd_val:.1%} × 60% × {fmt_vnd(loan_vnd)} = **{fmt_vnd(expected_loss_base)}**")
        st.markdown('</div>', unsafe_allow_html=True)

    # ─────────────────────────────────────────────────────────────────────────
    # FULL WIDTH — IFRS 9
    # ─────────────────────────────────────────────────────────────────────────
    st.markdown('<div class="card-dark">', unsafe_allow_html=True)
    st.markdown('<div class="card-title" style="color:#f8fafc;">📂 IFRS 9 Loan Loss Provisioning</div>', unsafe_allow_html=True)
    st.caption("Provision size depends on which stage the loan is classified in — driven by credit risk change since origination.")
    stage_rows = [
        (1,"Performing",      "No significant increase in credit risk",      "12-month EL",            stage1_prov, active_stage==1),
        (2,"Underperforming", "Significant increase in credit risk (SICR)",  "Lifetime EL",            stage2_prov, active_stage==2),
        (3,"Credit-Impaired", "Objective evidence of impairment / default",  "Lifetime EL (full LGD)", stage3_prov, active_stage==3),
    ]
    prov_html = ""
    for stg,status,trigger,basis,prov,is_active in stage_rows:
        cls = "prov-active" if is_active else ""
        tag = " ◉ CURRENT" if is_active else ""
        prov_html += (
            f'<tr class="{cls}"><td>Stage {stg}{tag}</td><td>{status}</td>'
            f'<td style="font-size:12px;color:#94a3b8;">{trigger}</td>'
            f'<td>{basis}</td>'
            f'<td style="font-weight:700;color:#60a5fa;">{fmt_vnd(prov)}</td></tr>'
        )
    st.markdown(f"""
    <table class="prov-table">
      <thead><tr>
        <th style="text-align:left">Stage</th><th>Status</th><th>Trigger</th>
        <th>Provision Basis</th><th>Provision Required</th>
      </tr></thead>
      <tbody>{prov_html}</tbody>
    </table>""", unsafe_allow_html=True)
    st.caption(
        f"Stage 1: {fmt_vnd(stage1_prov)} · Stage 2: {fmt_vnd(stage2_prov)} · Stage 3: {fmt_vnd(stage3_prov)}")
    st.markdown('</div>', unsafe_allow_html=True)

    # ─────────────────────────────────────────────────────────────────────────
    # FULL WIDTH — STRESS TEST
    # ─────────────────────────────────────────────────────────────────────────
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">🔬 Stress Test — Policy Sensitivity, Headroom & Deltas</div>', unsafe_allow_html=True)
    st.caption("PTI ≤ 45%, DTI ≤ 55%. Headroom = buffer before policy breach. Deltas = change vs base case.")
    stress_html = ""
    for row in stress_results:
        pti_cls = "pass" if row["PTI OK"] else "fail"
        dti_cls = "pass" if row["DTI OK"] else "fail"
        ov_map  = {"PASS":("pass","✓ PASS"),"REVIEW":("warn","~ REVIEW"),"FAIL":("fail","✗ FAIL")}
        ov_cls, ov_text = ov_map[row["Overall"]]
        h_pti_c = "#059669" if row["H_PTI"]>0.10 else ("#d97706" if row["H_PTI"]>0 else "#dc2626")
        h_dti_c = "#059669" if row["H_DTI"]>0.10 else ("#d97706" if row["H_DTI"]>0 else "#dc2626")
        d_pti   = f'{row["ΔPTI"]:+.0%}' if row["Scenario"] != "Base Case" else "—"
        d_pmt   = (f'+{fmt_vnd(row["ΔPmt"])}' if row["ΔPmt"]>0 else fmt_vnd(row["ΔPmt"])) if row["Scenario"] != "Base Case" else "—"
        stress_html += (
            f'<tr><td>{row["Scenario"]}</td>'
            f'<td class="{pti_cls}">{row["PTI"]:.0%}</td>'
            f'<td class="{dti_cls}">{row["DTI"]:.0%}</td>'
            f'<td style="color:{h_pti_c};font-weight:600;">{row["H_PTI"]:+.0%}</td>'
            f'<td style="color:{h_dti_c};font-weight:600;">{row["H_DTI"]:+.0%}</td>'
            f'<td style="color:#6b7280;font-size:12px;">{d_pti}</td>'
            f'<td>{fmt_vnd(row["Pmt"])}</td>'
            f'<td style="color:#6b7280;font-size:12px;">{d_pmt}</td>'
            f'<td class="{ov_cls}">{ov_text}</td></tr>'
        )
    st.markdown(f"""
    <table class="stress-table">
      <thead><tr>
        <th style="text-align:left">Scenario</th>
        <th>PTI</th><th>DTI</th>
        <th>PTI Headroom</th><th>DTI Headroom</th>
        <th>ΔPTI</th><th>Monthly Pmt</th><th>ΔPmt</th>
        <th>Verdict</th>
      </tr></thead>
      <tbody>{stress_html}</tbody>
    </table>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # ─────────────────────────────────────────────────────────────────────────
    # FULL WIDTH — PORTFOLIO VIEW
    # ─────────────────────────────────────────────────────────────────────────
    st.markdown('<div class="card-dark">', unsafe_allow_html=True)
    st.markdown('<div class="card-title" style="color:#f8fafc;">🗂️ Portfolio View — 100 Identical Loans</div>', unsafe_allow_html=True)
    st.caption(f"If the bank books {PORT_N} loans with this exact risk profile.")
    p1,p2,p3,p4,p5 = st.columns(5)
    p1.metric("Total EAD",       fmt_vnd(loan_vnd * PORT_N))
    p2.metric("Interest Income",  fmt_vnd(port_income))
    p3.metric("Portfolio EL",    fmt_vnd(port_el))
    p4.metric("Capital Req.",    fmt_vnd(port_capital))
    p5.metric("Net Revenue",     fmt_vnd(port_net))
    exp_defaults = pd_val * PORT_N
    st.markdown(
        f'<div style="margin-top:14px;padding:12px 16px;background:#1e293b;border-radius:10px;font-size:13px;color:#94a3b8;">'
        f'📌 At PD = {pd_val:.1%}, expects ~<strong style="color:#f8fafc;">{exp_defaults:.1f} defaults</strong> '
        f'out of {PORT_N} loans → losses of <strong style="color:#f87171;">{fmt_vnd(port_el)}</strong>. '
        f'Portfolio RAROC: <strong style="color:{"#4ade80" if raroc>15 else "#fbbf24"}">{raroc:.1f}%</strong> · '
        f'Risk weight: {risk_weight:.0%} · '
        f'{"Qualifying Retail" if risk_weight==0.75 else "Standard / Elevated"}'
        f'</div>', unsafe_allow_html=True)
    pricing_df = pd.DataFrame({
        "PD Band":      ["< 5%","5–15%","15–30%",">30%"],
        "Risk Premium": ["+2%","+5%","+8%","+12%"],
        "Risk Weight":  ["75%","75%","100%","150%"],
        "This Loan":    ["◉" if pd_band=="< 5%" else "○",
                         "◉" if pd_band=="5% – 15%" else "○",
                         "◉" if pd_band=="15% – 30%" else "○",
                         "◉" if pd_band=="> 30%" else "○"],
    })
    st.table(pricing_df)
    st.markdown('</div>', unsafe_allow_html=True)

    with st.expander("📊 Amortization Schedule (EMI)", expanded=False):
        df_disp = df_emi.copy()
        for c in ["Opening Balance","Principal","Interest","Payment","Closing Balance"]:
            df_disp[c] = df_disp[c].apply(fmt_vnd)
        rows_html = "".join(
            f"<tr><td>{int(r['Month'])}</td><td>{r['Opening Balance']}</td>"
            f"<td>{r['Principal']}</td><td>{r['Interest']}</td>"
            f"<td>{r['Payment']}</td><td>{r['Closing Balance']}</td></tr>"
            for _, r in df_disp.iterrows())
        st.markdown(
            f'<div style="overflow-x:auto;max-height:340px;overflow-y:auto;">'
            f'<table class="amort-table"><thead><tr>'
            f'<th>Month</th><th>Opening</th><th>Principal</th>'
            f'<th>Interest</th><th>Payment</th><th>Closing</th>'
            f'</tr></thead><tbody>{rows_html}</tbody></table></div>',
            unsafe_allow_html=True)

    st.caption("⚠️ Simplified model for demonstration. Not for official underwriting or regulatory reporting.")

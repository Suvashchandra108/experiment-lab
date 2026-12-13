"""Experiment Lab toolkit: streamlit run app.py"""
import json

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

from lab.stats import duration_days, sample_size_per_arm, srm_check, two_proportion_test

st.set_page_config(page_title="Experiment Lab", layout="wide")
st.title("Experiment Lab")
st.caption("Plan an A/B test, check it is healthy, and read it out. The same tools power the two case studies in this repo.")

plan, health, readout, cases = st.tabs(["1. Plan: sample size", "2. Health: SRM check", "3. Read out a result", "Case studies"])

with plan:
    a, b, c = st.columns(3)
    base = a.number_input("Baseline rate (%)", 0.1, 99.0, 12.8, 0.1) / 100
    mde = b.number_input("Smallest change worth detecting (percentage points)", 0.05, 20.0, 1.0, 0.05) / 100
    daily = c.number_input("Eligible users per day", 10, 10_000_000, 220, 10)
    a2, b2, c2 = st.columns(3)
    alpha = a2.select_slider("Significance level", [0.01, 0.05, 0.1], 0.05)
    power = b2.select_slider("Power", [0.7, 0.8, 0.9], 0.8)
    share = c2.slider("Share of traffic in the test", 0.1, 1.0, 1.0, 0.1)
    try:
        n = sample_size_per_arm(base, mde, alpha, power)
        days = duration_days(n, daily, share_in_test=share)
        m1, m2, m3 = st.columns(3)
        m1.metric("Users per arm", f"{n:,}")
        m2.metric("Total users", f"{2 * n:,}")
        m3.metric("Days to run", f"{days:,}")
        if days > 42:
            st.warning("Over six weeks. Consider a bigger change to detect, a faster-moving primary metric, or more traffic.")
        grid = np.linspace(mde / 3, mde * 3, 40)
        curve = pd.DataFrame({"Change to detect (pts)": grid * 100,
                              "Days to run": [duration_days(sample_size_per_arm(base, g, alpha, power), daily, share_in_test=share) for g in grid]})
        st.plotly_chart(px.line(curve, x="Change to detect (pts)", y="Days to run", log_y=True), use_container_width=True)
        st.caption("Halving the change you want to detect roughly quadruples the test length.")
    except ValueError as e:
        st.error(str(e))

with health:
    st.markdown("A sample ratio mismatch (SRM) means users were not split as planned, so the result can't be trusted until the cause is found.")
    a, b, c = st.columns(3)
    na = a.number_input("Users in A", 1, 10**9, 44700)
    nb = b.number_input("Users in B", 1, 10**9, 45489)
    exp = c.number_input("Planned share in A", 0.01, 0.99, 0.5)
    p = srm_check(int(na), int(nb), exp)
    (st.error if p < 0.01 else st.success)(f"SRM p-value = {p:.4f}. " + ("Likely a split problem: investigate before reading results." if p < 0.01 else "No sign of a split problem."))

with readout:
    a, b = st.columns(2)
    with a:
        st.subheader("Control (A)")
        na = st.number_input("Users", 1, 10**9, 44700, key="na")
        xa = st.number_input("Converted", 0, 10**9, 8502, key="xa")
    with b:
        st.subheader("Treatment (B)")
        nb = st.number_input("Users", 1, 10**9, 45489, key="nb")
        xb = st.number_input("Converted", 0, 10**9, 8279, key="xb")
    if xa <= na and xb <= nb:
        t = two_proportion_test(int(xa), int(na), int(xb), int(nb))
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("A", f"{t.p_a:.2%}")
        c2.metric("B", f"{t.p_b:.2%}", f"{t.diff * 100:+.2f} pts")
        c3.metric("95% CI (pts)", f"{t.ci_low * 100:+.2f} to {t.ci_high * 100:+.2f}")
        c4.metric("p-value", f"{t.p_value:.4f}")
        if t.ci_high < 0:
            st.error("B is worse, and the whole interval is below zero.")
        elif t.ci_low > 0:
            st.success("B is better, and the whole interval is above zero.")
        else:
            st.info("Inconclusive: the interval includes zero. Decide using the smallest change you said was worth detecting.")
        st.caption("Defaults are the Cookie Cats day-7 retention numbers.")

with cases:
    olist = json.load(open("cases/olist/results.json"))
    cc = json.load(open("cases/cookie-cats/results.json"))
    st.subheader("Olist: why growth isn't compounding")
    st.markdown(f"GMV grew **{olist['yoy_aug']['gmv']:.0%}** year on year (Aug 2017 to Aug 2018), all from new buyers "
                f"(**{olist['yoy_aug']['buyers']:+.0%}**); orders per buyer and order value were flat. Late orders "
                f"({olist['late_share']:.1%}) average **{olist['avg_review_late']}** stars vs **{olist['avg_review_on_time']}** on time.")
    st.image("docs/img/olist-review-by-lateness.png")
    st.subheader("Cookie Cats: keep the gate at level 30")
    st.markdown(f"Moving the gate to level 40 cut day-7 retention by **{cc['retention_7']['diff_pts']} points** "
                f"(95% CI {cc['retention_7']['ci95_pts'][0]} to {cc['retention_7']['ci95_pts'][1]}). "
                f"But the split itself is off (SRM p = {cc['srm_p_value']:.3f}), so check assignment before acting.")
    st.image("docs/img/cookie-cats-effects.png")

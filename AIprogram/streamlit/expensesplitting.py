"""
Streamlit App: Share the Expenditure
File: share_the_expenditure.py

How it works (short):
 - User enters total amount and number of people.
 - Optionally provides names (newline-separated) and each person's contribution.
 - App computes equal share and shows for each person how much they owe (negative) or should receive back (positive).
 - If the sum of contributions doesn't equal the total, the app highlights the mismatch and offers a button to normalize (scale) contributions to match the total.

To run:
 1. Create a virtual env (optional): python -m venv .venv
 2. Activate it and install streamlit and pandas: pip install streamlit pandas
 3. Run: streamlit run share_the_expenditure.py
"""

import streamlit as st
import pandas as pd
import numpy as np

# --- PAGE CONFIG ---
st.set_page_config(page_title="Share the Expenditure", layout="centered")

# --- ADD BACKGROUND COLOR USING CUSTOM CSS ---
page_bg = f"""
<style>
[data-testid="stAppViewContainer"] {{
    background: linear-gradient(135deg, #f9e2af, #a1c4fd, #c2e9fb);
    background-attachment: fixed;
}}

[data-testid="stHeader"] {{
    background: rgba(0,0,0,0);
}}

[data-testid="stSidebar"] > div:first-child {{
    background: linear-gradient(180deg, #f8b4d9, #f6d365);
    color: black;
}}

h1, h2, h3, h4, h5, h6 {{
    color: #0d3b66 !important;
}}

div.stButton > button:first-child {{
    background-color: #1fa2ff;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 8px 16px;
}}

div.stButton > button:first-child:hover {{
    background-color: #0d8bff;
}}
</style>
"""

st.markdown(page_bg, unsafe_allow_html=True)

# --- TITLE ---
st.title("💸 Share the Expenditure — Dinner / Trip")

st.markdown(
    "Enter the total bill, number of people, and optionally names and who contributed how much.\n"
    "The app will compute equal shares and show who owes or should get back money."
)

# --- Inputs -------------------------------------------------
total = st.number_input("Total amount (₹)", min_value=0.0, value=0.0, step=10.0, format="%.2f")
num_people = st.number_input("Number of people", min_value=1, value=2, step=1, format="%d")

col1, col2 = st.columns([1, 1])
with col1:
    add_names = st.checkbox("Add names and individual contributions (optional)")
with col2:
    show_chart = st.checkbox("Show bar chart for owed/receive", value=True)

names = []
contributions = []

if add_names:
    raw = st.text_area("Enter names (one per line). If blank, generic Person 1..N will be used.")
    if raw.strip():
        names = [n.strip() for n in raw.splitlines() if n.strip()]

    if names and len(names) != num_people:
        st.info(f"You entered {len(names)} names but set number of people = {num_people}.\n"
                "App will use provided names; missing names will be filled as 'Person X'.")

    final_names = []
    for i in range(int(num_people)):
        default_name = names[i] if i < len(names) else f"Person {i+1}"
        col_a, col_b = st.columns([2, 1])
        with col_a:
            person_name = st.text_input(f"Name for person #{i+1}", value=default_name, key=f"name_{i}")
        with col_b:
            contrib = st.number_input(f"Contribution (₹)", min_value=0.0, value=0.0, step=1.0, format="%.2f", key=f"contrib_{i}")
        final_names.append(person_name)
        contributions.append(contrib)
    names = final_names
else:
    names = [f"Person {i+1}" for i in range(int(num_people))]
    for i in range(int(num_people)):
        key = f"contrib_{i}"
        if key not in st.session_state:
            st.session_state[key] = 0.0
        contributions.append(st.session_state[key])

if st.button("Calculate split"):
    n = int(num_people)
    if n == 0:
        st.error("Number of people must be at least 1.")
    else:
        equal_share = float(total) / n if n > 0 else 0.0

        if len(contributions) < n:
            contributions += [0.0] * (n - len(contributions))
        elif len(contributions) > n:
            contributions = contributions[:n]

        total_contrib = float(np.sum([float(x) for x in contributions]))

        df = pd.DataFrame({
            "name": names,
            "contribution": [float(x) for x in contributions]
        })
        df["equal_share"] = equal_share
        df["difference"] = df["contribution"] - df["equal_share"]

        st.subheader("Summary")
        st.write(f"**Total bill:** ₹{total:.2f}")
        st.write(f"**Equal share per person:** ₹{equal_share:.2f}")
        st.write(f"**Sum of contributions:** ₹{total_contrib:.2f}")

        if abs(total_contrib - total) > 0.01:
            st.warning(
                "Sum of contributions doesn't equal the total bill. You can either:\n"
                "- Accept the current inputs (app uses equal share for calculations), or\n"
                "- Click the button below to scale (normalize) contributions so they sum to the total bill."
            )
            if st.button("Normalize contributions to match total"):
                if total_contrib == 0:
                    df["contribution"] = total / n
                else:
                    factor = total / total_contrib
                    df["contribution"] = df["contribution"] * factor
                df["difference"] = df["contribution"] - df["equal_share"]
                st.success("Contributions normalized to match total.")

        df["owes (₹)"] = df.apply(lambda r: round(-r["difference"], 2) if r["difference"] < 0 else 0.0, axis=1)
        df["receives (₹)"] = df.apply(lambda r: round(r["difference"], 2) if r["difference"] > 0 else 0.0, axis=1)

        df_display = df[["name", "contribution", "equal_share", "owes (₹)", "receives (₹)"]]
        st.dataframe(df_display.style.format({"contribution": "₹{:.2f}", "equal_share": "₹{:.2f}"}), height=300)

        total_owes = df["owes (₹)"].sum()
        total_receives = df["receives (₹)"].sum()
        st.write(f"**Total owed by people:** ₹{total_owes:.2f}")
        st.write(f"**Total to be received by people:** ₹{total_receives:.2f}")

        st.subheader("Quick settle suggestion")
        debtors = df[df["difference"] < 0][["name", "difference"]].copy()
        creditors = df[df["difference"] > 0][["name", "difference"]].copy()
        debtors["amount"] = -debtors["difference"]
        creditors["amount"] = creditors["difference"]

        debtors = debtors.sort_values("amount", ascending=False).reset_index(drop=True)
        creditors = creditors.sort_values("amount", ascending=False).reset_index(drop=True)

        transfers = []
        i = 0
        j = 0
        while i < len(debtors) and j < len(creditors):
            pay_amount = min(debtors.loc[i, "amount"], creditors.loc[j, "amount"])
            transfers.append((debtors.loc[i, "name"], creditors.loc[j, "name"], round(pay_amount, 2)))
            debtors.loc[i, "amount"] -= pay_amount
            creditors.loc[j, "amount"] -= pay_amount
            if abs(debtors.loc[i, "amount"]) < 0.01:
                i += 1
            if abs(creditors.loc[j, "amount"]) < 0.01:
                j += 1

        if transfers:
            for payer, receiver, amt in transfers:
                st.write(f"**{payer}** pays **{receiver}**: ₹{amt:.2f}")
        else:
            st.write("No transfers needed — everyone paid exactly the equal share.")

        if show_chart:
            st.subheader("Owed / Receive chart")
            chart_df = df.set_index("name")["difference"]
            st.bar_chart(chart_df)

        csv = df_display.to_csv(index=False)
        st.download_button("Download breakdown as CSV", data=csv, file_name="expense_breakdown.csv", mime="text/csv")

st.markdown("---")
st.caption("Tips: You can leave names blank to use generic names. To split by weight or custom shares, extend the UI by adding 'weight' inputs and compute shares proportionally.")


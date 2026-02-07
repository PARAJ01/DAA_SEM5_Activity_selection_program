import streamlit as st
import pandas as pd

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Activity Selection Problem",
    page_icon="📊",
    layout="centered"
)

# ---------- HEADER ----------
st.title("📊 Activity Selection Problem")
st.caption("Greedy Algorithm | Design & Analysis of Algorithms")

st.markdown(
    """
    **Objective:** Select the maximum number of non-conflicting activities  
    using the **earliest finishing time** greedy strategy.
    """
)

st.divider()

# ---------- INPUT ----------
st.subheader("🔢 Enter Number of Activities")
n = st.number_input("Number of activities", min_value=1, max_value=20, value=6)

st.subheader("⏱️ Enter Start and Finish Times")

data = []
for i in range(n):
    col1, col2 = st.columns(2)
    with col1:
        s = st.number_input(f"Start Time of A{i+1}", min_value=0, key=f"s{i}")
    with col2:
        f = st.number_input(f"Finish Time of A{i+1}", min_value=0, key=f"f{i}")
    data.append([f"A{i+1}", s, f])

df = pd.DataFrame(data, columns=["Activity", "Start Time", "Finish Time"])

st.divider()

# ---------- PROCESS ----------
if st.button("🚀 Select Activities"):
    st.subheader("📋 Given Activities")
    st.dataframe(df, use_container_width=True)

    # Sort by finishing time
    sorted_df = df.sort_values(by="Finish Time").reset_index(drop=True)

    st.subheader("🔽 Activities Sorted by Finish Time")
    st.dataframe(sorted_df, use_container_width=True)

    # Greedy Selection
    selected = []
    last_finish = -1

    for _, row in sorted_df.iterrows():
        if row["Start Time"] >= last_finish:
            selected.append(row)
            last_finish = row["Finish Time"]

    selected_df = pd.DataFrame(selected)

    st.subheader("✅ Selected Activities (Optimal Set)")
    st.success(f"Maximum number of activities selected: {len(selected_df)}")
    st.dataframe(selected_df, use_container_width=True)

    # Timeline view
    st.subheader("📈 Activity Timeline")
    for _, row in selected_df.iterrows():
        st.write(
            f"**{row['Activity']}** : {row['Start Time']} ➜ {row['Finish Time']}"
        )

st.divider()

# ---------- FOOTER ----------
st.caption("Made with ❤️ using Streamlit | Greedy Algorithm Project")

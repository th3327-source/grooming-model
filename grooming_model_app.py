import streamlit as st

st.set_page_config(page_title="Grooming School Model", layout="wide")

st.title("Grooming School Financial Model")

# =========================
# SIDEBAR INPUTS
# =========================

st.sidebar.header("Revenue")

tuition = st.sidebar.slider("Tuition per student", 3000, 20000, 8000, 500)
addon = st.sidebar.slider("Add-on revenue per student", 0, 5000, 1000, 100)

students = st.sidebar.slider("Students per cohort", 5, 40, 20)
cohorts = st.sidebar.slider("Cohorts per year", 1, 12, 6)

service = st.sidebar.slider("Service revenue per year", 0, 500000, 50000, 5000)

# -------------------------

st.sidebar.header("Variable Cost per Student")

consumables = st.sidebar.slider("Consumables", 0, 2000, 500, 50)
materials = st.sidebar.slider("Materials", 0, 2000, 200, 50)
animal = st.sidebar.slider("Practice animal cost", 0, 2000, 300, 50)
cert = st.sidebar.slider("Certification cost", 0, 2000, 100, 50)

# -------------------------

st.sidebar.header("Fixed Costs (Annual)")

rent = st.sidebar.slider("Rent per year", 0, 1000000, 240000, 10000)
teacher = st.sidebar.slider("Teacher salary per year", 0, 1000000, 288000, 10000)
admin = st.sidebar.slider("Admin cost", 0, 500000, 120000, 5000)
marketing = st.sidebar.slider("Marketing cost", 0, 500000, 80000, 5000)
equipment = st.sidebar.slider("Equipment depreciation", 0, 500000, 80000, 5000)
renovation = st.sidebar.slider("Renovation depreciation", 0, 500000, 100000, 5000)
utilities = st.sidebar.slider("Utilities / overhead", 0, 300000, 50000, 5000)

# =========================
# CALCULATIONS
# =========================

total_students = students * cohorts

revenue_per_student = tuition + addon
total_revenue = revenue_per_student * total_students + service

variable_cost_per_student = consumables + materials + animal + cert
total_variable_cost = variable_cost_per_student * total_students

total_fixed_cost = (
    rent + teacher + admin + marketing + equipment + renovation + utilities
)

total_cost = total_variable_cost + total_fixed_cost

profit = total_revenue - total_cost
margin = profit / total_revenue if total_revenue > 0 else 0

# =========================
# OUTPUT
# =========================

col1, col2, col3, col4 = st.columns(4)

col1.metric("Revenue", f"{total_revenue:,.0f}")
col2.metric("Cost", f"{total_cost:,.0f}")
col3.metric("Profit", f"{profit:,.0f}")
col4.metric("Margin", f"{margin:.1%}")

st.divider()

colA, colB, colC = st.columns(3)

with colA:
    st.subheader("Revenue")
    st.write(f"Revenue per student: {revenue_per_student}")
    st.write(f"Total students: {total_students}")
    st.write(f"Service revenue: {service}")
    st.write(f"Total Revenue: {total_revenue:,.0f}")

with colB:
    st.subheader("Variable Costs")
    st.write(f"Cost per student: {variable_cost_per_student}")
    st.write(f"Total students: {total_students}")
    st.write(f"Total Variable Cost: {total_variable_cost:,.0f}")

with colC:
    st.subheader("Fixed Costs")
    st.write(f"Rent: {rent}")
    st.write(f"Teacher: {teacher}")
    st.write(f"Admin: {admin}")
    st.write(f"Marketing: {marketing}")
    st.write(f"Equipment: {equipment}")
    st.write(f"Renovation: {renovation}")
    st.write(f"Utilities: {utilities}")
    st.write(f"Total Fixed Cost: {total_fixed_cost:,.0f}")

st.divider()

st.subheader("Profit Structure")

st.write("Profit = Revenue - Cost")
st.write(f"{total_revenue:,.0f} - {total_cost:,.0f} = {profit:,.0f}")

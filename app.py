import streamlit as st
import requests

API = "http://127.0.0.1:8000"

st.title("Leave Management System")

menu = st.sidebar.selectbox("Menu", ["Apply Leave", "View Leaves"])

# Apply Leave
if menu == "Apply Leave":
    emp_id = st.number_input("Employee ID")
    leave_type = st.text_input("Leave Type")
    start = st.date_input("Start Date")
    end = st.date_input("End Date")
    reason = st.text_input("Reason")

    if st.button("Submit"):
        data = {
            "employee_id": emp_id,
            "leave_type": leave_type,
            "start_date": str(start),
            "end_date": str(end),
            "reason": reason
        }
        res = requests.post(f"{API}/leave", json=data)
        st.write(res.json())

# View Leaves
elif menu == "View Leaves":
    if st.button("Refresh"):
        pass

    res = requests.get(f"{API}/leave")
    leaves = res.json()

    for l in leaves:
        st.write(l)

        col1, col2 = st.columns(2)

        with col1:
            if st.button(f"Approve {l['id']}"):
                requests.put(f"{API}/leave/{l['id']}?status=Approved")
                st.success("Approved!")
                st.rerun()

        with col2:
            if st.button(f"Reject {l['id']}"):
                requests.put(f"{API}/leave/{l['id']}?status=Rejected")
                st.error("Rejected!")
                st.rerun()
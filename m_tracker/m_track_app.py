import streamlit as st
import pandas as pd
from datetime import date
from entities.datastore import DataStore

if "store" not in st.session_state:
    st.session_state.store = DataStore()

store = st.session_state.store

st.title("M-Track Management System")

menu = st.sidebar.selectbox(
    "Menu", 
    [
        "Dashboard",
        "Add New Sacco", 
        "Add New Vehicle", 
        "Add New Route", 
        "Add New Expense Category", 
        "Add New Revenue Source", 
        "Submit Daily Revenue",
        "Submit Daily Expenses",
        "View All Data"
    ]
)

if menu == "Dashboard":
    st.subheader("M-Track Dashboard")

    # Filter Options
    filter_option = st.radio(
        "Filter KPIs by:",
        ["All Time", "Today", "Single Date", "Date Range"]
    )

    revenue = list(store.revenue.values())
    expense = list(store.expense.values())

    # Apply Filters
    if filter_option == "Today":
        today = date.today()
        revenue = [rv for rv in revenue if rv.day == today]
        expense = [ec for ec in expense if ec.day == today]

    elif filter_option == "Single Date":
        selected_date = st.date_input("Select Date", value=date.today())
        revenue = [rv for rv in revenue if rv.day == selected_date]
        expense = [ec for ec in expense if ec.day == selected_date]

    elif filter_option == "Date Range":
        start_date, end_date = st.date_input(
            "Select Date Range",
            value=(date.today(), date.today())
        )
        revenue = [rv for rv in revenue if start_date <= rv.day <= end_date]
        expense = [ec for ec in expense if start_date <= ec.day <= end_date]

    # Calculate KPIs
    total_revenue = sum(rv.amount for rv in revenue)
    total_expense = sum(ec.amount for ec in expense)
    net_income = total_revenue - total_expense

   # Show KPIs
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Revenue", f"KES {total_revenue:,.2f}")
    with col2:
        st.metric("Total Expenses", f"KES {total_expense:,.2f}")
    with col3:
        st.metric("Net Income", f"KES {net_income:,.2f}")

    # Data for charts
    revenue_data = pd.DataFrame([
    {
        "Date": i.day,
        "Vehicle": store.vehicles[i.vehicle_id].model 
                   if i.vehicle_id in store.vehicles else i.vehicle_id,
        "Source": store.revenue_sources[r.source_id].revenue_source_name 
                  if i.source_id in store.revenue_sources else i.source_id,
        "Route": store.routes[i.route_id].route_name 
                 if i.route_id and i.route_id in store.routes else None,
        "Description": i.description,
        "Amount": i.amount,
    }
    for i in store.revenue.values()
])

    expense_data = pd.DataFrame([
        {
            "Date": e.day,
            "Category": e.category_id,
            "Vehicle": e.vehicle_id,
            "Description": e.description,
            "Amount": e.amount,
        }
        for e in store.expense.values()
    ])

    # Charts
    st.write("## Analytics")

    # Revenue vs Expense Over Time
    df_rev = revenue_data.groupby("Date")["Amount"].sum().reset_index(name="Revenue") if not revenue_data.empty else pd.DataFrame(columns=["Date", "Revenue"])
    df_exp = expense_data.groupby("Date")["Amount"].sum().reset_index(name="Expense") if not expense_data.empty else pd.DataFrame(columns=["Date", "Expense"])
    df_trend = pd.merge(df_rev, df_exp, on="Date", how="outer").fillna(0)

    st.write("### Revenue vs Expense Over Time")
    st.line_chart(df_trend.set_index("Date"))

    # Expense Distribution
    st.write("### Expense Distribution by Category")
    if not expense_data.empty:
        exp_dist = expense_data.groupby("Category")["Amount"].sum()
        st.bar_chart(exp_dist)
    else:
        st.write("No expense data available")

    # Revenue per Vehicle
    st.write("### Revenue by Vehicle")
    if not revenue_data.empty:
        rev_vehicle = revenue_data.groupby("Vehicle")["Amount"].sum()
        st.bar_chart(rev_vehicle)
    else:
        st.write("No expense data available")

    # Revenue per Route
    st.write("### Revenue by Route")
    if not revenue_data .empty:
        rev_route = revenue_data.groupby("Route")["Amount"].sum()
        st.bar_chart(rev_route)
    else:
        st.write("No Revenue data available")

    # Expense per Vehicle
    st.write("### Expense by Vehicle")
    if not expense_data.empty:
        exp_vehicle = expense_data.groupby("Vehicle")["Amount"].sum()
        st.bar_chart(exp_vehicle)
    else:
        st.write("No expense data available")

    # Net Income per Vehicle
    st.write("### Net Income by vehicle")
    if not revenue_data.empty and not expense_data.empty:
        rev_vehicle = rev_vehicle = revenue_data.groupby("Vehicle")["Amount"].sum()
        exp_vehicle = exp_vehicle = expense_data.groupby("Vehicle")["Amount"].sum()
        net_income_vehicle = rev_vehicle.subtract(exp_vehicle, fill_value=0)
        st.bar_chart(net_income_vehicle)
    else:
        st.write("No net income data avalable")

elif menu == "Add New Sacco":
    st.subheader("Add New Sacco")

    sacco_name = st.text_input("Sacco Name")
    if st.button("Add Sacco"):
        try:
            s = store.add_sacco(sacco_name)
            st.success(f"Sacco '{s.sacco_name}' added with ID {s.sacco_id}")
        except ValueError as e:
            st.error(str(e))

elif menu == "Add New Vehicle":
    st.subheader("Add New Vehicle")

    if not store.saccos:
        st.warning("Please add a Sacco first.")
    else:
        vehicle_id = st.text_input("Vehicle ID (e.g., KAA 123X)")
        model = st.text_input("Model (e.g., Toyota Hiace)")
        capacity = st.number_input("Capacity", min_value=1, step=1)
        year = st.number_input("Year", min_value=2005, step=1)

        sacco_choice = st.selectbox("Select Sacco", [s.sacco_name for s in store.saccos.values()])

        if st.button("Add Vehicle"):
            try:
                v = store.add_vehicle(vehicle_id, model, int(capacity), int(year), sacco_choice)
                st.success(f"Vehicle '{v.vehicle_id}' added to Sacco '{sacco_choice}'")
            except ValueError as e:
                st.error(str(e))

elif menu == "Add New Route":
    st.subheader("Add New Route")

    route_name = st.text_input("Route Name")
    if st.button("Add Route"):
        try:
            r = store.add_route(route_name)
            st.success(f"Route '{r.route_name}' added with ID {r.route_id}")
        except ValueError as e:
            st.error(str(e))

elif menu == "Add New Expense Category":
    st.subheader("Add New Expense Category")

    expense_category_name = st.text_input("Expense Category")
    if st.button("Add Expense Category"):
        try:
            ec = store.add_expense_category(expense_category_name)
            st.success(f"Expense Category '{ec.expense_category_name}' added with ID {ec.expense_category_id}")
        except ValueError as e:
            st.error(str(e))   

elif menu == "Add New Revenue Source":
    st.subheader("Add New Revenue Source")

    revenue_source_name = st.text_input("Revenue Source")
    if st.button("Add Revenue Source"):
        try:
            rs = store.add_revenue_source(revenue_source_name)
            st.success(f"Revenue Source '{rs.revenue_source_name}' added with ID {rs.revenue_source_id}")
        except ValueError as e:
            st.error(str(e))  

elif menu == "Submit Daily Revenue":
    st.subheader("Submit Daily Revenue")

    if not store.revenue_sources or not store.vehicles:
        st.warning("Please add revenue sources and vehicles first.")
    else:
        day = st.date_input("Select Date", value=date.today())
        source_name = st.selectbox("Revenue Source", [i.revenue_source_name for i in store.revenue_sources.values()])
        vehicle_id = st.selectbox("Vehicle", list(store.vehicles.keys()))

        route_name = None
        if source_name.lower() == "passenger fare":
            if store.routes:
                route_name = st.selectbox(
                    "Route",
                    [r.route_name for r in store.routes.values()]
            )
            else:
                st.warning("Passenger fare requires a route.")
                route_name = None

        description = st.text_input("Description (optional)")
        amount = st.number_input("Amount")

        if st.button("Add Revenue"):
            try:
                rv = store.add_revenue(
                    day=day,
                    vehicle_id=vehicle_id,
                    source_name=source_name,
                    route_name=route_name,
                    description=description,
                    amount=amount
                )
                st.success(f"Revenue recorded: {rv}")
            except ValueError as e:
                st.error(str(e))   

elif menu == "Submit Daily Expenses":
    st.subheader("Submit Daily Expense")

    if not store.expense_categories or not store.vehicles:
        st.warning("Please add expense categories and vehicles first.")
    else:
        day = st.date_input("Select Date", value=date.today())
        expense_category_name = st.selectbox(
            "Expense Category",
            [ec.expense_category_name for ec in store.expense_categories.values()]
        )
        vehicle_id = st.selectbox(
            "Vehicle",
            [v.vehicle_id for v in store.vehicles.values()]
        )    
        description = st.text_input("Description (optional)")
        amount = st.number_input("Amount", min_value=0.0)

        if st.button("Add Expense"):
            try:
                ec = store.add_expense(
                    day=day,
                    vehicle_id=vehicle_id,
                    expense_category_name=expense_category_name,
                    amount=amount,
                    description=description
                )
                st.success(f"Expense recorded: {ec}")
            except ValueError as ex:
                st.error(str(ex))                         


elif menu == "View All Data":
    st.subheader("All Data")

    st.subheader("Details")

    # Show Saccos
    if store.saccos:
        st.write("### Saccos")
        st.dataframe([{"ID": s.sacco_id, "Name": s.sacco_name} for s in store.saccos.values()])
    else:
        st.info("No Saccos yet.")

    # Show Vehicles
    if store.vehicles:
        st.write("### Vehicles")
        st.dataframe([
            {
                "ID": v.vehicle_id,
                "Model": v.model,
                "Capacity": v.capacity,
                "Year": v.year,
                "Sacco ID": v.sacco_id
            }
            for v in store.vehicles.values()
        ])
    else:
        st.info("No Vehicles yet.")

    # Show Routes
    if store.routes:
        st.write("### Routes")
        st.dataframe([{"ID": r.route_id, "Name": r.route_name} for r in store.routes.values()])
    else:
        st.info("No Routes yet.")

    # Show Expense Categories
    if store.expense_categories:
        st.write("### Expense Categories")
        st.dataframe([{"ID": ec.expense_category_id, "Name": ec.expense_category_name} for ec in store.expense_categories.values()])   
    else:
        st.info("No Expense Categories yet")     

    # Show Revenue Sources
    if store.revenue_sources:
        st.write("### Revenue Sources")
        st.dataframe([{"ID": rs.revenue_source_id, "Name": rs.revenue_source_name} for rs in store.revenue_sources.values()])   
    else:
        st.info("No Revenue Sources yet")   

    # Show Revenue    
    if store.revenue:
        st.write("### Revenue")
        st.dataframe([{
            "ID": rv.revenue_id,
            "Date": rv.day,
            "Vehicle": rv.vehicle_id,
            "Source": rv.source_id,
            "Route": rv.route_id,
            "Description": rv.description,
            "Amount": rv.amount,
        } 
        for rv in store.revenue.values()])
    else:
        st.info("No Revenue yet") 

    # Show expenses







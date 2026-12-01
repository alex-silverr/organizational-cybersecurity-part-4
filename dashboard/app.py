
import pandas as pd
import plotly.express as px
import streamlit as st

# PAGE CONFIGURATION

st.set_page_config(
    page_title="Execution Results Dashboard",
    page_icon="📊",
    layout="wide"
)

# SAMPLE DATA
# Replace this function with database queries later.
# Passwords and tokens are masked for safety.

@st.cache_data
def load_dashboard_data():

    executions = pd.DataFrame([
        {"execution_id": 1, "started_at": "2026-11-25 09:00", "status": "completed", "scope": "Authorized Lab A"},
        {"execution_id": 2, "started_at": "2026-11-26 10:15", "status": "completed", "scope": "Authorized Lab A"},
        {"execution_id": 3, "started_at": "2026-11-27 11:30", "status": "completed", "scope": "Authorized Lab B"},
        {"execution_id": 4, "started_at": "2026-11-28 14:05", "status": "completed", "scope": "Authorized Lab B"},
        {"execution_id": 5, "started_at": "2026-11-30 16:40", "status": "completed", "scope": "Authorized Lab A"},
    ])

    successes = pd.DataFrame([
        {"execution_id": 1, "username": "lab_alice", "password": "********", "result": "success"},
        {"execution_id": 2, "username": "lab_bob", "password": "********", "result": "success"},
        {"execution_id": 3, "username": "lab_alice", "password": "********", "result": "success"},
        {"execution_id": 4, "username": "lab_dana", "password": "********", "result": "success"},
        {"execution_id": 5, "username": "lab_erin", "password": "********", "result": "success"},
    ])

    failures = pd.DataFrame([
        {
            "execution_id": run,
            "username": f"lab_user_{i:02d}",
            "password": "********",
            "result": "failure"
        }
        for run, count in [
            (1, 7), (2, 8), (3, 5), (4, 6), (5, 9)
        ]
        for i in range(1, count + 1)
    ])

    tokens = pd.DataFrame([
        {
            "execution_id": 2,
            "token_reference": "token-001",
            "token_preview": "********a1f2",
            "kind": "Lab API token"
        },
        {
            "execution_id": 4,
            "token_reference": "token-002",
            "token_preview": "********c3d4",
            "kind": "Lab session token"
        },
        {
            "execution_id": 5,
            "token_reference": "token-003",
            "token_preview": "********e5f6",
            "kind": "Lab API token"
        },
    ])

    scanned_tables = pd.DataFrame([
        {"execution_id": 1, "table_name": "sample_accounts"},
        {"execution_id": 2, "table_name": "sample_accounts"},
        {"execution_id": 3, "table_name": "sample_users"},
        {"execution_id": 4, "table_name": "sample_users"},
        {"execution_id": 5, "table_name": "sample_accounts"},
    ])

    return executions, successes, failures, tokens, scanned_tables

# LOAD DATA

executions, successes, failures, tokens, scanned_tables = load_dashboard_data()

# DASHBOARD HEADER

st.title("🛡️ Cybersecurity Execution Dashboard")

st.caption(
    "Execution monitoring, credential attempts, "
    "discovered tokens and database scanning results"
)

st.info(
    "Demo mode: displaying fictional laboratory records. "
    "Database integration is not configured yet."
)

# NAVIGATION TABS

home, run_details, credentials_tab, tokens_tab, scanned_tab = st.tabs([
    "🏠 Home",
    "🕒 Executions",
    "🔑 Credentials",
    "🎟️ Tokens",
    "🗄️ Scanned Tables"
])

# HOME TAB

with home:

    st.header("Dashboard Overview")

    success_count = len(successes)
    failure_count = len(failures)
    attempt_count = success_count + failure_count

    success_rate = (
        success_count / attempt_count * 100
        if attempt_count else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Executions", len(executions))
    col2.metric("Successful Attempts", success_count)
    col3.metric("Failed Attempts", failure_count)
    col4.metric("Success Rate", f"{success_rate:.1f}%")

    st.divider()

    # SUCCESS / FAILURE GRAPH

    left, right = st.columns([1.2, 1])

    with left:

        st.subheader("Success vs Failure Analysis")

        chart_df = pd.DataFrame({
            "Outcome": ["Successful", "Failed"],
            "Attempts": [success_count, failure_count]
        })

        chart_choice = st.radio(
            "Select Chart Type",
            ["Bar Chart", "Pie Chart"],
            horizontal=True
        )

        if chart_choice == "Bar Chart":

            st.bar_chart(
                chart_df.set_index("Outcome"),
                y="Attempts"
            )

        else:

            fig = px.pie(
                chart_df,
                names="Outcome",
                values="Attempts",
                hole=0.35,
                title="Attempt Distribution"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    with right:

        st.subheader("Recent Executions")

        st.dataframe(
            executions.sort_values(
                "execution_id",
                ascending=False
            ).head(5),
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    # SUCCESSFUL CREDENTIALS

    st.subheader("✅ Successful Credential Records")

    st.dataframe(
        successes[[
            "execution_id",
            "username",
            "password"
        ]],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # DISCOVERED TOKENS
    
    st.subheader("🎟️ Discovered Token Records")

    st.dataframe(
        tokens,
        use_container_width=True,
        hide_index=True
    )

# EXECUTIONS TAB

with run_details:

    st.header("Execution History")

    selected_run = st.selectbox(
        "Select Execution ID",
        sorted(
            executions["execution_id"].tolist(),
            reverse=True
        )
    )

    selected_exec = executions.loc[
        executions["execution_id"] == selected_run
    ]

    st.subheader("Execution Information")

    st.dataframe(
        selected_exec,
        use_container_width=True,
        hide_index=True
    )

    # Filter data for selected execution

    run_successes = successes.loc[
        successes["execution_id"] == selected_run
    ]

    run_failures = failures.loc[
        failures["execution_id"] == selected_run
    ]

    run_tokens = tokens.loc[
        tokens["execution_id"] == selected_run
    ]

    run_tables = scanned_tables.loc[
        scanned_tables["execution_id"] == selected_run
    ]

    a, b, c = st.columns(3)

    a.metric("Successful Attempts", len(run_successes))
    b.metric("Failed Attempts", len(run_failures))
    c.metric("Tokens Found", len(run_tokens))

    st.divider()

    # Individual execution tabs

    success_view, failed_view, token_view, table_view = st.tabs([
        "✅ Successful Pairs",
        "❌ Failed Pairs",
        "🎟️ Tokens",
        "🗄️ Scanned Tables"
    ])

    with success_view:

        st.subheader("Successful Credentials")

        st.dataframe(
            run_successes,
            use_container_width=True,
            hide_index=True
        )

    with failed_view:

        st.subheader("Failed Credentials")

        st.dataframe(
            run_failures,
            use_container_width=True,
            hide_index=True
        )

    with token_view:

        st.subheader("Tokens Discovered")

        st.dataframe(
            run_tokens,
            use_container_width=True,
            hide_index=True
        )

    with table_view:

        st.subheader("Database Tables Scanned")

        st.dataframe(
            run_tables,
            use_container_width=True,
            hide_index=True
        )

# CREDENTIALS TAB

with credentials_tab:

    st.header("Credential Attempt History")

    outcome = st.radio(
        "Filter by Result",
        ["All", "Successful", "Failed"],
        horizontal=True
    )

    combined = pd.concat(
        [successes, failures],
        ignore_index=True
    )

    if outcome == "Successful":

        combined = combined.loc[
            combined["result"] == "success"
        ]

    elif outcome == "Failed":

        combined = combined.loc[
            combined["result"] == "failure"
        ]

    st.dataframe(
        combined.sort_values(
            "execution_id",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

# TOKENS TAB

with tokens_tab:

    st.header("Discovered Token History")

    st.caption(
        "Only masked token previews are displayed."
    )

    st.dataframe(
        tokens,
        use_container_width=True,
        hide_index=True
    )

# SCANNED TABLES TAB

with scanned_tab:

    st.header("Scanned Database Tables")

    st.dataframe(
        scanned_tables,
        use_container_width=True,
        hide_index=True
    )

# FOOTER

st.divider()

st.caption(
    "Cybersecurity Dashboard | Authorized Testing Only"
)


import pandas as pd
import plotly.express as px
import streamlit as st

# PAGE CONFIGURATION

st.set_page_config(
    page_title="Execution Results Dashboard",
    page_icon="📊",
    layout="wide"
)

# DATABASE CONNECTION
conn = st.connection("mariadb", type="sql")

# LOAD DATA
@st.cache_data
def load_dashboard_data():

    executions = conn.query('SELECT RunHistory.id, Mode.mode, RunHistory.success  \
                            FROM RunHistory  \
                            LEFT JOIN Mode  \
                            ON Mode.id = RunHistory.mode;', ttl=600)

    success_runs = conn.query('SELECT * from RunHistory \
                            WHERE success = 1;', ttl=600)

    fail_runs = conn.query('SELECT * from RunHistory \
                            WHERE success = 0;', ttl=600)

    successes = conn.query('SELECT * from SuccessCredentials;', ttl=600)

    failures = conn.query('SELECT * from FailureCredentials;', ttl=600)

    tokens = conn.query('SELECT * from FoundTokens;', ttl=600)

    scanned_tables = conn.query('SELECT * from TablesSearched;', ttl=600)

    modes = conn.query('SELECT * from Mode;')

    return executions, successes, failures, tokens, scanned_tables, success_runs, fail_runs, modes

# LOAD DATA
executions, successes, failures, tokens, scanned_tables, success_runs, fail_runs, modes = load_dashboard_data()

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

    success_runs_count = len(success_runs)
    fail_runs_count = len(fail_runs)

    success_rate = (
        success_count / attempt_count * 100
        if attempt_count else 0
    )

    col1, col2, col3, col4, col5, col6 = st.columns(6)

    col1.metric("Total Executions", len(executions))
    col2.metric("Successful Executions", len(success_runs))
    col3.metric("Failed Executions", len(fail_runs))
    col4.metric("Successful Login Attempts", success_count)
    col5.metric("Failed Login Attempts", failure_count)
    col6.metric("Success Rate", f"{success_rate:.1f}%")

    st.divider()

    # SUCCESS / FAILURE GRAPH

    left, right = st.columns([1.2, 1])

    with left:

        st.subheader("Success vs Failure Analysis")

        logins_tab, executions_tab = st.tabs([
            "Login Attempts",
            "Script Executions"
        ])
        with logins_tab:
            chart_df = pd.DataFrame({
                "Outcome": ["Successful", "Failed"],
                "Attempts": [success_count, failure_count]
            })

            login_chart_choice = st.radio(
                "Chart Type",
                ["Bar Chart", "Pie Chart"],
                horizontal=True,
                key="login_radio"
            )

            if login_chart_choice == "Bar Chart":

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
        with executions_tab:
            chart_df = pd.DataFrame({
                "Outcome": ["Successful", "Failed"],
                "Attempts": [success_runs_count, fail_runs_count]
            })

            exec_chart_choice = st.radio(
                "Chart Type",
                ["Bar Chart", "Pie Chart"],
                horizontal=True,
                key="exec_radio"
            )

            if exec_chart_choice == "Bar Chart":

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

        st.subheader("Latest Executions")

        st.dataframe(
            executions.sort_values(
                "id",
                ascending=False
            ).select(
                "mode", "success"
            ).head(5),
            use_container_width=True,
            hide_index=True
        )


    st.divider()

    # SUCCESSFUL CREDENTIALS
    st.subheader("✅ Successful Credential Records")

    st.dataframe(
        successes[[
            "id",
            "username",
            "passwd"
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
            executions["id"].tolist(),
            reverse=True
        )
    )

    selected_exec = executions.loc[
        executions["id"] == selected_run
    ]

    st.subheader("Execution Information")

    st.dataframe(
        selected_exec,
        use_container_width=True,
        hide_index=True
    )

    # Filter data for selected execution

    run_successes = successes.loc[
        successes["id"] == selected_run
    ]

    run_failures = failures.loc[
        failures["id"] == selected_run
    ]

    run_tokens = tokens.loc[
        tokens["id"] == selected_run
    ]

    run_tables = scanned_tables.loc[
        scanned_tables["id"] == selected_run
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
            "id",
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

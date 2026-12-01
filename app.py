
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

    executions = conn.query("SELECT RunHistory.id, RunHistory.run_on, Mode.mode, \
                            CASE \
                                WHEN success = 1 \
                                THEN 'success' \
                                ELSE 'failure' \
                            END AS script_success,\
                            (\
                                SELECT COUNT(*) FROM SuccessCredentials\
                                WHERE run = RunHistory.id\
                            ) AS successful_attempts,\
                            (\
                                SELECT COUNT(*) FROM FailureCredentials\
                                WHERE run = RunHistory.id\
                            ) AS failed_attempts\
                            FROM RunHistory \
                            LEFT JOIN Mode ON Mode.id = RunHistory.mode;", ttl=600)

    success_runs = conn.query('SELECT * from RunHistory \
                            WHERE success = 1;', ttl=600)

    fail_runs = conn.query('SELECT * from RunHistory \
                            WHERE success = 0;', ttl=600)

    successes = conn.query('SELECT * from SuccessCredentials;', ttl=600)

    failures = conn.query('SELECT * from FailureCredentials;', ttl=600)

    tokens = conn.query('SELECT * from FoundTokens;', ttl=600)

    # scanned_tables = conn.query('SELECT * from TablesSearched;', ttl=600)

    modes = conn.query('SELECT * from Mode;')

    return executions, successes, failures, tokens, success_runs, fail_runs, modes

# LOAD DATA
executions, successes, failures, tokens, success_runs, fail_runs, modes = load_dashboard_data()

# DASHBOARD HEADER
st.title("🛡️ Cybersecurity Execution Dashboard")

st.caption(
    "Execution monitoring, credential attempts, "
    "discovered tokens and database scanning results"
)

# st.info(
#     "Demo mode: displaying fictional laboratory records. "
#     "Database integration is not configured yet."
# )

# NAVIGATION TABS
home, run_details, credentials_tab, tokens_tab = st.tabs([
    "🏠 Home",
    "🕒 Executions",
    "🔑 Credentials",
    "🎟️ Tokens"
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
                "run_on", "mode", "script_success"
            ).head(5),
            use_container_width=True,
            hide_index=True,
            column_config={
                "run_on": st.column_config.Column(
                    label="Timestamp",
                    disabled=True
                ),
                "mode": st.column_config.Column(
                    label="Script Mode",
                    disabled=True
                ),
                "script_success": st.column_config.Column(
                    label="Script Result",
                    disabled=True
                )
            }
        )


    st.divider()
    display_home_creds, display_home_tokens = st.columns([1.2, 1])

    with display_home_creds:

        # SUCCESSFUL CREDENTIALS
        st.subheader("✅ Credentials Found")

        st.dataframe(
            successes.sort_values(
                "id",
                ascending=False
            ).select(
                "username", "passwd"
            ).head(10),
            use_container_width=True,
            hide_index=True,
            column_config={
                "username": st.column_config.Column(
                    label="Username",
                    disabled=True
                ),
                "passwd": st.column_config.Column(
                    label="Password",
                    disabled=True
                )
            }
        )

    with display_home_tokens:

        # DISCOVERED TOKENS
        st.subheader("🎟️ Tokens Discovered")

        st.dataframe(
            tokens.sort_values(
                "id",
                ascending=False
            ).select(
                "token"
            ).head(10),
            use_container_width=True,
            hide_index=True,
            column_config={
                "token": st.column_config.Column(
                    label="Token",
                    disabled=True
                )
            }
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

    st.dataframe(
        selected_exec.sort_values(
            "id",
            ascending=False
        ).select(
            "run_on", "mode", "script_success", "successful_attempts", "failed_attempts"
        ),
        use_container_width=True,
        hide_index=True,
        column_config={
            "run_on": st.column_config.Column(
                label="Timestamp",
                disabled=True
            ),
            "mode": st.column_config.Column(
                label="Mode",
                disabled=True
            ),
            "script_success": st.column_config.Column(
                label="Script Result",
                disabled=True
            ),
            "successful_attempts": st.column_config.Column(
                label="№ Successful Login Attempts",
                disabled=True
            ),
            "failed_attempts": st.column_config.Column(
                label="№ Failed Login Attempts",
                disabled=True
            )
        }
    )

    st.divider()

    st.subheader("Run Information")

    # Filter data for selected execution

    run_successes = successes.filter(
        cond=successes["run"] == selected_run
        )

    run_failures = failures.filter(
        cond=failures["run"] == selected_run
    )

    run_tokens = tokens.filter(
        cond=tokens["run"] == selected_run
    )

    a, b, c = st.columns(3)

    a.metric("Successful Attempts", len(run_successes))
    b.metric("Failed Attempts", len(run_failures))
    c.metric("Tokens Found", len(run_tokens))

    # Individual execution tabs

    success_view, failed_view, token_view = st.tabs([
        "✅ Successful Pairs",
        "❌ Failed Pairs",
        "🎟️ Tokens",
    ])

    with success_view:

        st.subheader("Successful Credentials")

        st.dataframe(
            run_successes.select(
                "username", "passwd"
            ),
            use_container_width=True,
            hide_index=True,
            column_config={
                "username": st.column_config.Column(
                    label="Username",
                    disabled=True
                ),
                "passwd": st.column_config.Column(
                    label="Password",
                    disabled=True
                )
            }
        )

    with failed_view:

        st.subheader("Failed Credentials")

        st.dataframe(
            run_failures.select(
                "username", "passwd"
            ),
            use_container_width=True,
            hide_index=True,
            column_config={
                "username": st.column_config.Column(
                    label="Username",
                    disabled=True
                ),
                "passwd": st.column_config.Column(
                    label="Password",
                    disabled=True
                )
            }
        )

    with token_view:

        st.subheader("Tokens Discovered")

        st.dataframe(
            run_tokens.select(
                "token"
            ),
            use_container_width=True,
            hide_index=True,
            column_config={
                "token": st.column_config.Column(
                    label="Token",
                    disabled=True
                )
            }
        )

# CREDENTIALS TAB
with credentials_tab:

    st.header("Credential Discovery History")

    outcome = st.radio(
        "Filter by Result",
        ["All", "Successful", "Failed"],
        horizontal=True
    )

    creds_list = pd.DataFrame()

    if outcome == "Successful":

        creds_list = successes.select(
            "username", "passwd"
        ).drop_duplicates()

    elif outcome == "Failed":

        creds_list = failures.select(
            "username", "passwd"
        ).drop_duplicates()

    else:
        creds_list = pd.concat(
            [successes, failures],
            ignore_index=True
        ).select(
            "username", "passwd"
        ).drop_duplicates()


    st.dataframe(
        creds_list,
        use_container_width=True,
        hide_index=True,
        column_config={
            "username": st.column_config.Column(
                label="Username",
                disabled=True
            ),
            "passwd": st.column_config.Column(
                label="Password",
                disabled=True
            )
        }
    )

# TOKENS TAB
with tokens_tab:

    st.header("Token Discovery History")

    st.dataframe(
        tokens.select(
            "token"
        ).drop_duplicates(),
        use_container_width=True,
        hide_index=True,
        column_config={
            "token": st.column_config.Column(
                label="Token",
                disabled=True
            )
        }
    )

# FOOTER

st.divider()

st.caption(
    "Cybersecurity Dashboard | Authorized Testing Only"
)

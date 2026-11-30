import mariadb
from .statestructure import StateDict

def gettables_node(state: StateDict) -> StateDict:
    """
    Recovers all tables in a database and adds them into a list
    """
    try:
        # Attempt to get db cursor from connection
        cursor = state.get("connection").cursor()

        # Fetch all tables in the database
        cursor.execute("Show tables;")

        # Store them to state in list mode
        state["tables"] = [table[0] for table in cursor.fetchall()]

    except Exception as e:
        state["err"] = e
        state["ok"] = False

    return state
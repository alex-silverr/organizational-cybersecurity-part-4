import mariadb
from .statestructure import StateDict

def findtokens_node(state: StateDict) -> StateDict:
    """
    Looks through each text column in the db to find
    any text matching a GitHub access token
    """
    try:
        # Attempt to get db cursor from connection
        cursor = state.get("connection").cursor()
        tokens_found  = []

        # For each table, get the list of columns and their
        #   respective data type
        for table in state.get("tables"):
            cursor.execute("SELECT column_name, data_type FROM information_schema.columns WHERE table_name = ?", (table,))
            columns = cursor.fetchall()

            # For each column, if it's a text column, search
            #   for any entries matching a GitHub PAT
            for (col_name, col_type) in columns:
                if col_type == 'varchar':
        
                    cursor.execute(f"SELECT {col_name} FROM {table} WHERE {col_name} LIKE 'gh%'")
                    for entry in cursor.fetchall():
                        tokens_found.append(entry[0]) 

        # Add list of tokens found to state
        state["tokens_found"] += tokens_found

    except Exception as e:
        state["err"] = e
        state["ok"] = False

    return state
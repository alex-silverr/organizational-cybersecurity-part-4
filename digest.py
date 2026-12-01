import mariadb
from nodes.statestructure import StateDict
from conf import DIGEST_DB_USER, DIGEST_DB_PASSWORD, DEFAULT_DB_HOST, DEFAULT_DB_PORT, DEFAULT_DB_NAME

def fetch_mode(cursor, mode):
    """
    Fetches, from the database, the id of the 
    "mode" entry corresponding to the script 
    execution's mode
    """
    try:
        cursor.execute("SELECT id FROM Mode WHERE mode = ? ",
                        (mode,))
    except Exception as e:
        return e
    return cursor.fetchone()[0]

def digest_success(connection, credentials, run_no):
    """
    Saves the found credentials to database
    """
    try:
        query = "INSERT INTO SuccessCredentials (username, passwd, run)\
                VALUES (?, ?, ?)"
        values = [credential + (run_no,) for credential in credentials]

        cursor = connection.cursor()
        cursor.executemany(query, values)
        connection.commit()
    except Exception as e:
        return e
    
    return

def digest_failed(connection, credentials, run_no):
    """
    Saves the failed attepts to database
    """
    try:
        query = "INSERT INTO FailureCredentials (username, passwd, run)\
                VALUES (?, ?, ?)"
        values = [credential + (run_no,) for credential in credentials]

        cursor = connection.cursor()
        cursor.executemany(query, values)
        connection.commit()
    except Exception as e:
        return e
    
    return

def digest_tokens(connection, tokens, run_no):
    """
    Saves tokens found by the attack to database
    """
    try:
        query = "INSERT INTO FoundTokens (token, run)\
                VALUES (?, ?)"
        values = [(token, run_no) for token in tokens]

        cursor = connection.cursor()
        cursor.executemany(query, values)
        connection.commit()
    except Exception as e:
        return e

    return

def digest_tables(connection, tables):
    """
    Saves any new tables found to the database
    """
    try:
        query = "INSERT IGNORE INTO TablesSearched (tablename)\
                VALUES (?)"

        cursor = connection.cursor()
        cursor.executemany(query, tables)
        connection.commit()
    except Exception as e:
        return e

    return

def digest_run(results: StateDict):
    """
    Digest the results of a script run into the database.
    """

    try:
        connection = mariadb.connect(
            user=DIGEST_DB_USER,
            password=DIGEST_DB_PASSWORD,
            host='mariadb',
            # host='127.0.0.1',
            port=DEFAULT_DB_PORT,
            database='runs_db'
        )
        cursor = connection.cursor()

        query = "INSERT INTO RunHistory (mode, success)\
                VALUES (?, ?)"
        values = (
            fetch_mode(cursor, results.get("mode")),
            results.get("ok"),
        )

        cursor.execute(query, values)
        run_no = cursor.lastrowid
        connection.commit()

        digest_success(connection,
                    results.get("credentials_found"),
                    run_no)
        digest_failed(connection,
                    results.get("failed_attempts"),
                    run_no)
        digest_tokens(connection,
                    results.get("tokens_found"),
                    run_no)
        digest_tables(connection,
                    results.get("tables"))
    except Exception as e:
        return e
    
    return

    

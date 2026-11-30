from typing import TypedDict, Literal, Dict, List
from mariadb.connections import Connection

# Structure of the "state" variable in each phase of the attack
#   Mode is the attack mode, either dictionary or brute force
#   Users is a list of usernames to be used in the attack
#   Credentials found is a list of username/password pairs that
#     yielded positive login
#   Connection is the connection with the MariaDB database
#   Tables is the complete list of tables contained in the db
#   Tokens found is a list of tokens found in the db
#   Num attempts is the number of attempts to be made in 
#     brute force mode. Default is 100
#   Path is the path for the wordlist in dictionary mode.
#     Default is the Kali Linux 'rockyou' wordlist
#   DB host, port and name are database information for connection
#   Verbose is a flag that determines whether each login
#     attempt should be printed on console or not
#   OK is a flag that determines if the process is proceeding
#     correctly or if there has been any issues or errors
#   Err is any error 
class StateDict(TypedDict):
    mode: Literal["dictionary", "brute_force"]
    users: List[str]
    credentials_found: List[tuple[str, str]]
    failed_attempts: List[tuple[str, str]]
    connection: Connection
    tables: List[str]
    tokens_found: List[str]
    num_attempts: int
    path: str
    db_host: str
    db_port: int
    db_name: str
    verbose: bool
    ok: bool
    err: any
    result: str
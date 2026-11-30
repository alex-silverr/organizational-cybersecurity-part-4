from typing import List
from .statestructure import StateDict
from conf import DEFAULT_MAX_ATTEMPTS, ROCKYOU_PWDS_PATH, DEFAULT_DB_HOST, DEFAULT_DB_PORT, DEFAULT_DB_NAME

def validate_node(state: StateDict) -> StateDict:
    """
    Validate data passed to the script and initialize omitted data with the default values
    """

    try:
        # Checks if the mode is set as either "dictionary" or "brute_force"
        # Throws a value error exception otherwise
        if state.get("mode", None) not in ["dictionary", "brute_force"]:
            raise ValueError("Mode must be either dictionary or brute_force")
        
        # Checks if the list of users was correctly passed as a parameter
        # Throws a value error exception otherwise
        users = state.get("users", None)
        if not (users and isinstance(users, List) and 
                all(isinstance(user, str) for user in users)):
            raise ValueError("Must pass user list in a list of strings format")
        
        # Initializes list of credentials and tokens found
        state["credentials_found"] = []
        state["tokens_found"] = []

        # Initializes list of faield attempts
        state["failed_attempts"] = []

        # Verifies if the verbose tag was passed as true, otherwise initialize as false
        if not state.get("verbose"):
            state["verbose"] = False

        # Set default number of attempts if brute force mode was selected but number of
        # attempts was not explicitly declared
        if state.get("mode") == "brute_force" and not state.get("num_attempts"):
            state["num_attempts"] = DEFAULT_MAX_ATTEMPTS

        # Set default wordlist to use if dictionary mode was selected but wordlist path
        # was not explicitly declared
        if state.get("mode") == "dictionary" and not state.get("path"):
            state["path"] = ROCKYOU_PWDS_PATH

        # Initializes db information from configuration file
        state["db_host"] = DEFAULT_DB_HOST
        state["db_port"] = DEFAULT_DB_PORT
        state["db_name"] = DEFAULT_DB_NAME

        # Verifies if there's any leftover error somehow
        if state.get("err", None):
            raise Exception(state.get("err"))
        
        # If everything was properly verified and initialized, greenlight next step
        state["ok"] = True       

    except Exception as e:
        state["err"] = e
        state["ok"] = False

    return state
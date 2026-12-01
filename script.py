import argparse
from nodes.statestructure import StateDict
from conf import DEFAULT_MAX_ATTEMPTS
from graph import makegraph
from digest import digest_run

def build_report(result: StateDict):
    """
    Builds a readable report from the result of the 
    graph execution.
    """
    message = "------------------------------\n"
    message += f"Results of script execution in {result.get("mode")} mode: \n"
    message += "** Success **\n" if result.get("ok") else "** Failure **\n"
    
    if result.get("credentials_found"):
        message += "Credentials found:\n"
        for (username, password) in result.get("credentials_found"):
            message += f"\t usr: {username}, pwd: {password}\n"

    if result.get("tokens_found"):
        message += "Tokens found:\n"
        for token in result.get("tokens_found"):
            message += f"\t {token}\n"

    if not result.get("ok"):
        message += "Reason for failure:\n"
        message += f"{result.get("err")}\n"

    message += "------------------------------"

    return message


def user_list(arg):
    """
    Splits a string on commas, used for user list
    argument.
    """
    return arg.split(',')


def main():
    # Gets arguments from command line call
    # Also offers a short description for if
    #   called with the help flag (-h)
    parser = argparse.ArgumentParser(description=
        "\tOrganizational and Societal Cybersecurity CA  Part 4:\n\
        Brute-force attack using LangGraph, on a MariaDB database in Localhost\n\
        By:\n\
        \tMuhammad Arshman Noor - 20096163\n\
        \tAlexandre Peres Oliveira da Silva - 20096284\n\
        \tKhawaja Abdul Moiz - 20089410",
        formatter_class=argparse.RawTextHelpFormatter
    )

    # Mode argument: choice of brute force or dictionary attack
    parser.add_argument("-mode", choices=["dictionary", "brute_force"], required=True, 
                        help="Attack mode, 'dictionary' or 'brute_force'")

    # Users argument: list of usernames to try, sepparated by comma
    parser.add_argument('-users', type=user_list,  required=True,
                        help="List of usernames to test, separated by , with no space")

    # Attempts argument: optiona,  passed to request non-default 
    #   number of attempts for a brute force attack
    parser.add_argument("-attempts", type=int, default=DEFAULT_MAX_ATTEMPTS,
                        help="Optional: number of tries for brute force mode")
    
    # Verbose argument: optional, if passed, each username/password
    #   login attempt will be printed on the terminal
    parser.add_argument("--verbose", action='store_true', default=False,
                        help="Optional: prints each username/password combination attempt")
    args = parser.parse_args()

    # Data structure built with the arguments passed in the
    #   terminal script call
    data = StateDict(
        mode=args.mode,
        users=args.users,
        num_attempts=args.attempts,
        verbose=args.verbose
    )

    # Createss graph (from graph.py)
    app = makegraph()

    # Invokes graph with the data structure created with
    #   terminal script call arguments, and builds a readable
    #   report with the result
    
    r = app.invoke(data)
    print(build_report(r))
    try:
        digest_run(r)
    except Exception as e:
        print(f"Results could not be saved to the database: {e}")

if __name__ == "__main__":
    main()
from langgraph.graph import StateGraph, START, END
from nodes.statestructure import StateDict
from nodes.validate import validate_node
from nodes.bruteforce import bruteforce_node
from nodes.dictionary import dictionary_node
from nodes.tables import gettables_node
from nodes.findtokens import findtokens_node

def mode_router(state: StateDict) -> StateDict:
    """
    Router that redirects the flow towards the node 
    corresponding to the appropriate mode, dictionary 
    or brute force. To be executed after the validate
    node.
    """
    mode = state.get("mode")

    # Directs to exit if there was some issue in the validation
    if not state.get("ok"):
        return "error"

    # Directs to the "dictionary" or "brute_force" node
    #   according to thhe mode chosen
    elif mode in ["dictionary", "brute_force"]:
        return mode

    # If somehow the mode was wrong, directs to exit as well
    else:
        return "error"

def ok_router(state: StateDict) -> StateDict:
    """
    Router that redirects flow to the end of the 
    execution in case sone issue or failure happens.
    """
    # Directs to next step if there was no issues
    if state.get("ok"):
        return "success"
    # Directs to exit if there was any issues
    else: 
        return "failure"

def makegraph():
    """
    Builds the LangGraph graph for the script execution: \n
    START -> Validate \n
    Validate -> Brute Force or Dictionary \n
    Brute Force or Dictionary -> Get Tables \n
    Get Tables -> Find Tokens \n
    Find Tokens -> END
    """
    graph = StateGraph(StateDict)
    graph.add_node("validate", validate_node)
    graph.add_node("dictionary", dictionary_node)
    graph.add_node("brute_force", bruteforce_node)
    graph.add_node("get_tables", gettables_node)
    graph.add_node("find_tokens", findtokens_node)

    # Starts at the Validation node
    graph.add_edge(START, "validate")

    # Continues to either the dictionary attack or 
    #   brute force attack node depending on the mode
    #   chosen at script call
    graph.add_conditional_edges("validate", mode_router,
                            {
                                "dictionary": "dictionary",
                                "brute_force": "brute_force",
                                "error": END
                            })

    # Continues from dictionary node to the table section node
    graph.add_conditional_edges("dictionary", ok_router,
                                {
                                    "success": "get_tables",
                                    "failure": END
                                })
    
    # Continues from brute force node to the table section node
    graph.add_conditional_edges("brute_force", ok_router,
                                {
                                    "success": "get_tables",
                                    "failure": END
                                })

    # Continues from the table selection node to the token 
    #   location node
    graph.add_conditional_edges("get_tables", ok_router,
                                {
                                    "success": "find_tokens",
                                    "failure": END
                                })

    # Ends after token location node
    graph.add_edge("find_tokens", END)

    # Returns the compiled graph
    return graph.compile()

def add_trace(state, action, result):

    state.trace.append(
        {
            "action": action,
            "result": result
        }
    )
import copy

def redux(reducers, initState):
  state = initState

  def applyReducers(action):
    nonlocal state
    for reducer in reducers:
      state = reducer(copy.deepcopy(state), action)
    return state

  return (applyReducers, lambda: state)

def historyReducerFactory():
  history = []
  def historyReducer(state, action):
    nonlocal history
    history.append({"state": state, "action": action})
    return state
  return (historyReducer, history)

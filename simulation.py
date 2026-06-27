import random
from redux import redux, historyReducerFactory

def laundryDayReducer(state, action):
  if action["type"] == "time_tick":
    state["laundry_days"] += 1
  return state

def sockLossFlow(stocks, tuple):
  source, sink, probability = tuple
  dsocks = 0
  for _ in range(stocks["socks"]):
    if random.random() < probability:
      dsocks += 1
  return {source: stocks[source] - dsocks, sink: stocks[sink] + dsocks}


def processFlowsReducer(state, action):
  if action["type"] != "time_tick":
    return state
  for flow in state["flows"]:
    source, sink, fx, probability = flow
    result = fx(state["stocks"], flow)
    state["stocks"][source] = result[source]
    state["stocks"][sink] = result[sink]
  return state


historyReducer, history = historyReducerFactory()
reducers = [processFlowsReducer, historyReducer, laundryDayReducer]



sockTupleSize = 2 
total_loss_awareness_threshold = 0.1


# flow type
# fx: (source, sink) -> (source, sink)



laundry_day_freq = 14

simulation_days = 365* 4

sinks = ["washing_machine", "dryer", "walking_to_apartment"]

initialNumSocks = sockTupleSize * laundry_day_freq,

initState = {
  "laundry_days": 0,
  "stocks": {
  "socks": initialNumSocks,
  "washing_machine": 0,
  "dryer": 0,
  "walking_to_apartment": 0
  },
  "flows": [("socks", "washing_machine", sockLossFlow, 0.01),
          ("socks", "dryer", sockLossFlow, 0.02),
          ("socks", "walking_to_apartment", sockLossFlow, 0.005)]

}

apply, state = redux(reducers, initState)


for day in range(simulation_days // laundry_day_freq):
    apply({"type": "time_tick"})



print("Final state:", state())
print("Number of lost socks:", initialNumSocks - state()["stocks"]["socks"])

for timePoint in history:
  print(len(timePoint["state"]["stocks"]))
  
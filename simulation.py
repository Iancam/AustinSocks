import random
from redux import redux, historyReducerFactory

def sockLossReducer(state, action):
  # TODO: Implement logic to handle sock loss
  if action["type"] == "sock_loss":
    if len(state["loss_location"]) >= state["socks"]: 
      return state
    state["loss_location"].append(action["loss_opportunity"]["name"])
  return state

def laundryDayReducer(state, action):
  if action["type"] == "laundry_day":
    state["laundry_days"] += 1
  return state

historyReducer, history = historyReducerFactory()
reducers = [sockLossReducer, historyReducer, laundryDayReducer]



sockTupleSize = 2 
total_loss_awareness_threshold = 0.1


LD_loss_opportunities = [{"name": "Washing machine", "probability_of_loss": 0.01},
                         {"name": "Dryer", "probability_of_loss": 0.02},
                         {"name": "walking to apartment", "probability_of_loss": 0.005}]

laundry_day_freq = 14

simulation_days = 365* 4

initState = {
    "socks": sockTupleSize * laundry_day_freq, # Start with 14 pairs, all distinct
    "laundry_days": 0,

    "loss_location": [],
}

apply = redux(reducers, initState)

def handleSockLossProbability(state):
  for loss_opportunity in LD_loss_opportunities:
    for _ in range(state["socks"]):
      if random.random() < loss_opportunity["probability_of_loss"]:
        sockLossAction = {"type": "sock_loss", "loss_opportunity": loss_opportunity}
        apply(sockLossAction)


for day in range(simulation_days):
  
  if day % laundry_day_freq == 0:
    handleSockLossProbability(apply({"type": "get_state"}))
    apply({"type": "laundry_day"})
def derivedNumLostSocks(state):
  return len(state["loss_location"])

print("Final state:", apply({"type": "get_state"}))
print("Number of lost socks:", derivedNumLostSocks(apply({"type": "get_state"})))

for timePoint in history:
  print(derivedNumLostSocks(timePoint["state"]))
  
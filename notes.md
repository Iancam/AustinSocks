# Ian's Notes to himself (because he likes writing things down)

# fri june 26th 2026, 6:00pm

Following a conversation with austin about the system surrounding lost socks, I figured this would be a great opportunity to build a little systems dynamics framework. The best way I know how to organize stateful applications is with a redux architecture, so that's what I'm going to use.

In the first version, I did not formalize systems concepts like stocks and flows. This might have benefits, as the increased flexibility allows me to explore different aspects of systems that might disappear in a formal stock/flow diagramming environment.

In this system so far though, I _could_ represent the different loss locations as separate stocks, with flows, defined by the loss probabilities, between them.

## 6:45

gonna quickly try to implement a framework of stocks and flows.

Flows should basically be reducers that respond to a time tick action. But writing such a reducer is verbose, we should have a factory.

## 8:04

the basic framework is done, and it. seems flexible enough to describe simply losing socks.

Next steps might be to add the ability to find lost socks, for example, or the ability to buy more socks when enough socks have been lost.

representing delays would also be interesting, for example, you could represent the time it takes to realize a sock is lost, he time it takes to go to the store to buy a new one, etc.

Finally, it would be good to get a visualization of the simulation results.

## areas for further research @austin

Oh yeah! this is, at stands right now, a "markov process", which might be useful terminology for future research.

Another area of interest, when the model gets more sophisticated, might be one of the "multi-armed bandit" problems, where we try to balance exploration and exploitation.

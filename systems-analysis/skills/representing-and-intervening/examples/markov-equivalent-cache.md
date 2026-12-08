# Example: Cache Misses and Latency — Which Way Does It Run?

## Scenario

Dashboards show cache miss rate and p99 latency spiking together several times a day. One engineer says the misses cause the latency: requests fall through to the database. Another says it's the other way round: when the database is slow, cache fills time out and entries expire unrefreshed, so slow requests cause the misses.

## Without the skill

The model picks a side or proposes "pull a week of metrics and check how strongly miss rate and latency correlate." The correlation comes back strong. Both camps read it as support. A week of work produces nothing.

## With the skill

**Represent.** Two competing models, so the Intervene phase needs a test that separates them. Neither engineer can name one that the other would accept — the trigger for formal mode.

**Write the models as graphs and run the comparison:**

```bash
echo '{"models":{"MissesCauseSlow":{"edges":[["CacheMissRate","Latency"]]},
                 "SlowCausesMisses":{"edges":[["Latency","CacheMissRate"]]}}}' \
  | python3 "$CA_DIR/dag_check.py"
```

```
Markov equivalent: YES - same skeleton and v-structures. No observational data can
distinguish these; only an intervention can.

Observational tests (smallest conditioning set first):
  none - no conditional independence among observed variables separates these models.

Interventional tests (change X, watch Y):
  1. do(CacheMissRate) -> watch Latency    MissesCauseSlow: changes    SlowCausesMisses: no change
  2. do(Latency) -> watch CacheMissRate    SlowCausesMisses: changes    MissesCauseSlow: no change
```

That kills the correlation study before it starts: with two variables and an arrow either way, both models predict exactly the same data.

**Two ways forward.** Intervene directly — inject 200ms of latency on the database in staging and watch the miss rate (test 2). Or find a variable that enters the graph at a known point. Deploys flush the cache, and both engineers agree flushes raise the miss rate. Add it:

```bash
echo '{"models":{"MissesCauseSlow":{"edges":[["DeployFlush","CacheMissRate"],["CacheMissRate","Latency"]]},
                 "SlowCausesMisses":{"edges":[["DeployFlush","CacheMissRate"],["Latency","CacheMissRate"]]}}}' \
  | python3 "$CA_DIR/dag_check.py"
```

```
Markov equivalent: NO

Observational tests (smallest conditioning set first):
  1. DeployFlush _||_ Latency
     SlowCausesMisses: independent    MissesCauseSlow: dependent
     open path in MissesCauseSlow: DeployFlush -> CacheMissRate -> Latency
```

**Predict.** If misses cause latency, latency rises after deploys. If slow requests cause misses, deploys raise the miss rate but leave latency alone — in that model the miss rate is a collider, and the flush and the latency are independent causes of it.

**Intervene.** Overlay deploy timestamps on the latency graph for the past month: 14 deploys, the existing logs, no new instrumentation.

**Observe.** Miss rate jumps after every deploy; p99 doesn't move. The flush-induced misses are absorbed. Test 1 came back independent, which supports SlowCausesMisses — and with 14 clean flush events the test had the data to see an effect if one existed.

**Update.** Look at why the database slows down, not at the cache. Confirm with the staging latency injection before changing anything.

## What made this the hard case

The obvious move — measure the correlation — was guaranteed to be useless, and nothing about it *looks* useless. The script's "Markov equivalent: YES" is what stopped it. The second run shows the way out: a variable that both models agree feeds into one side gives an observational test that the bare two-variable version can't.

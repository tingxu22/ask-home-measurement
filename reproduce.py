"""Recompute the main numbers of the paper from data/. Needs only Python 3."""
import csv
from pathlib import Path
from statistics import mean, median

DATA = Path(__file__).resolve().parent / "data"


def load(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def count(rows, **want):
    return sum(all(r[k] == v for k, v in want.items()) for r in rows)


print("Control flows")
pairs = [(float(r["ask_home_kB"]), float(r["device_tile_kB"]))
         for r in load("upload_pairs.csv") if r["device_tile_kB"]]
print(f"  Ask Home sent more in {sum(a > t for a, t in pairs)}/{len(pairs)} pairs, "
      f"mean {mean(a for a, _ in pairs):.0f} kB vs {mean(t for _, t in pairs):.0f} kB")

trials = load("traffic_trials.csv")
for name in ("Ask Home", "device tile"):
    rows = [r for r in trials if r["interface"] == name]
    both = count(rows, large_sent_within_1s="yes", large_received_1_to_10s="yes")
    print(f"  {name}: both large-packet signs in {both}/{len(rows)} trials")

delays = load("command_delay.csv")
for device in ("RGBTW bulb", "multicolor bulb", "plug"):
    ask, tile = (median(float(r["delay_s"]) for r in delays
                        if r["device"] == device and r["interface"] == i)
                 for i in ("Ask Home", "device tile"))
    print(f"  {device}: median delay {ask:.2f} s (Ask Home) vs {tile:.2f} s (tile)")

print("Outdated device states")
state = load("state_trials.csv")
early = [r for r in state if float(r["editor_opened_s"]) < 5.5]
late = [r for r in state if float(r["editor_opened_s"]) >= 5.5]
waited = [r for r in early if float(r["submitted_s"]) >= 10]
print(f"  editor opened early: {count(early, stale='yes')}/{len(early)} stale")
print(f"  editor opened later: {count(late, stale='yes')}/{len(late)} stale")
print(f"  opened early, sent after 10 to 20 s: {count(waited, stale='yes')}/{len(waited)} stale")
for name, rows in (("library", state), ("earlier batch", early)):
    acts = [r for r in rows if r["wrong_action"]
            and r["batch"] == ("library" if name == "library" else "conditional")]
    print(f"  wrong actions, {name}: {count(acts, wrong_action='yes')}/{len(acts)}")

print("Overridden commands")
rules = [r for r in load("rule_library.csv") if r["in_paper"] == "yes"]
for s in ("active", "inactive"):
    rows = [r for r in rules if r["rule_state"] == s]
    bad = [r for r in rows if r["source_after"] == r["requested_source"]
           and r["target_after"] != r["requested_target"]]
    print(f"  rule {s}: {len(bad)}/{len(rows)} conflicts, "
          f"{count(bad, reply_confirms_target='yes')} confirmed by the reply")

print("Scope restriction")
scope = load("scope_library.csv")
refused = sum(r["result"].startswith("refused") for r in scope)
print(f"  answered {count(scope, result='answered')}, refused {refused}, "
      f"no confirmed reply {count(scope, result='no confirmed reply')}")
rep = load("scope_repeat.csv")
print(f"  repeated: {count(rep, answered_first='no', answered_second='yes')}/{len(rep)} "
      f"answered only the second time, "
      f"{count(rep, answered_first='yes', answered_second='no')} only the first time")

print("Documentation")
docs = load("documentation_library.csv")
print(f"  answered {len(docs) - count(docs, result='no information')}, "
      f"contradict {count(docs, result='contradicts')}, "
      f"omit a key condition {count(docs, result='omits key condition')}")

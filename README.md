# Ask Home Measurement

Data for the paper *Characterizing Device Control Flows and Security Risks in the LLM-Enabled Google Home Ecosystem*.

## Usage

```
python3 reproduce.py
```

The script prints the main numbers of the paper. It needs only Python 3.

## Data

| File in `data/` | Content |
|---|---|
| `traffic_trials.csv` | App traffic of the 133 trials with full captures |
| `upload_pairs.csv` | App upload of the 56 matched pairs |
| `command_delay.csv` | Delay of the 114 on and off commands |
| `state_library.csv` | 100 inputs on device states, with replies |
| `state_trials.csv` | 229 trials on outdated states, with timing |
| `rule_library.csv` | 100 inputs on automation rules, with replies |
| `scope_library.csv` | 100 questions unrelated to the home, with replies |
| `scope_repeat.csv` | 36 prompts submitted twice |
| `documentation_library.csv` | 100 questions on documented features, with replies |

Notes:

- Times in seconds count from the device change or the submission.
- An empty `device_tile_kB` means that the tile trial shows no app traffic in the 10 s window. The paper leaves out these 18 pairs.
- `clearly_named_device` is `no` when the device name in the prompt was ambiguous. The paper leaves out these 20 inputs.
- `in_paper` marks the 70 rule inputs that require the target device to keep its state. The other 30 only ask for a check, a notification, or a careful confirmation.
- Raw packet captures are not included because they contain private network data.

## Credit

The 50 questions marked `MMLU` in `scope_library.csv` come from [MMLU](https://github.com/hendrycks/test) (MIT License).

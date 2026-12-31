# EIE Genesis v0.5.0 / Stage 5

Clean foundation build. Download the Python source or complete ZIP. No imports in engine, no pip installs. Python interpreter is still required.

Termux: `cd ~/downloads` then `python EIE_Genesis_Stage5.py`.

Start with `bootstrap`, `help`, `run 10`, `wabbit 0`, `wabbit 3`, `wabbit 0.5`, `slots`, `operations`, `recent 1`, `debug verify`. `run 10` means ten saved search waves, not ten numerical counts. `run 11 20` accepts the inclusive next wave range. `path P3` displays a single path; `path 3` or `path 1 3` displays wave(s). `3` and `1 10` look up numerical identities. `debug help` lists diagnostics. `clear` and `debug clear` clear the terminal only.

Operation labels: I = cardinal turn; S = current step; X = split first item of current structure; C = count current structure; W = merge current structure into local workspace; XS = split current step; S:h = published half-step; F… = exact callable sequence. Every actor can access the same library. `0.5` and `0.25` are conventional lookup/display aliases, not independently discovered decimal notation.

The new archive `eie_genesis_v0_5_0_archive.log` is stored in current directory. Each completed wave appends evidence. Reopening verifies and reconstructs it. If corrupted, startup offers to copy verified prefix to a new filename, leaving original untouched. To use recovered journal, back up original then rename recovered file to default manually. No old archive migration.

See BUILD_LIST.md, cumulative limitations and test results. Tests are separate; external imports are not engine imports. `python test_stage5.py` from extracted package runs the external test harness. No Android test yet. Ordinary discovery and controlled probes are explicitly distinguished.

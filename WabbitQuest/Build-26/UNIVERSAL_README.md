# Wabbit Quest v0.26 — Universal Investigator

One box, five routes. The displayed `Wabbit >` is the input prompt, not part of your command. Type prefixes literally:

    help                         ordinary LLM chat (requires opt-in)
    > help                       universal investigator and command catalogue
    > Anima                      search available local evidence and Python interfaces
    > >> status                  consult EIE without modifying the native world
    > >>> n.status()             consult a real reviewed Python function
    >> help all                  direct EIE
    >> run 1                     direct shared-world native wave
    >>> n.status()               Python
    >>>> learn overview Anima    construct a local query program, test twice, publish
    >>>> overview                replay program against current local evidence
    > >>>> overview              consult published program
    >>>> show overview           inspect original plan and recorded evidence
    >>>> list                    list shared query programs
    >>>> verify                  verify stored plan and evidence integrity

`python -u START.py portal` launches the full trusted Python workshop. `python -u START.py` launches the browser server at http://127.0.0.1:8774/. The dock on seven primary pages has the same prefixes. Browser Python is an AST-checked set of real read calls, not arbitrary Python evaluation. Full Python, including assignment and multiline code, remains in the trusted terminal. No external service can execute arbitrary Python. `/quit` exits the terminal. Stop one writer before starting another. To continue an old save, back up your old data directory and use `--data /absolute/path/to/Librarium/data` with either launch mode.

The investigator searches the native world, known command routes, available function signatures, local native references, workspace witnesses, Willow recipes, workspace identities and master research. Search is bounded; no guarantee every relevant record is found. Private Chronicle and filesystem/OS/environment searches are excluded. A nested `> >> run 1` is rejected because consultation is read-only. `>> run 1` is the direct mutating route. `> > ...` resolves to the same universal investigator rather than recursive LLM calls.

Ordinary chat and optional universal interpretation use the configured external model only with `--enable-llm`, `OPENAI_API_KEY` and `WEDE_MODEL`. Universal interpretation has a read-only `universal_read` function tool in addition to existing `eie_read`. Model-requested bounded local evidence is sent to the provider; do not enter secrets. With the LLM disabled, ordinary chat reports that it is disabled, but `>` local search still works. No automatic private transcript sharing.

`>>>>` is an initial extensible command-program route, not a claim of autonomously discovered language. On explicit `learn`, host relevance rules construct a bounded query plan using the question, test it twice, and store the exact plan and evidence in the shared SQLite library. Names are immutable to preserve provenance. The recipe catalogue is available to registered Wabbits via `terminal.search` scope `query-programs`, and through the local workshop. Replay uses current state, not the old output. Integrity validation is not a mathematical proof. There is no autonomous command invention, automatic adoption by all native Wabbits, or remote synchronization yet. Direct Python writes are the trusted user's responsibility.

Focused regression TEST_UNIVERSAL26.py passed: five routes, persistent Python variables, multiline Python, recipe persistence and tamper rejection, simulated model consultation across routes, denied mutation and arbitrary browser execution, all seven real HTTP pages and token checks. Native state remained unchanged during these tests. The combined native-wave regression TEST_PORTAL26.py timed out without a result; no new wave-verification claim is made. Original engine modules remain byte-identical. Live paid LLM, Android and browser visual interaction were not tested. See UNIVERSAL_TEST_RESULTS.json.

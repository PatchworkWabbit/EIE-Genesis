# Development Conversations — archival protocol

Requested by PatchworkWabbit on 2026-12-31:

"okay i want downalodable transcripts of oue development conversations! past and from now on! every 5 messages and responses we have make a .txt and uplaod to github as development conversations!"

Interpretation: one batch per five completed user-message / assistant-response exchanges in development conversations. Preserve all visible assistant progress messages belonging to those exchanges as well. Use dated, sequential UTF-8 .txt files, preserving wording, code, results, rejected approaches, proposed improvements, outstanding work, and corrections. Record source conversation and sequence; include dates only at the precision actually known. Convert visual formatting to plain text and explicitly mark any inaccessible text or missing attachments. Never manufacture missing dialogue or represent a summary as a transcript. Exclude credentials, private unrelated conversations, hidden system instructions, and internal reasoning.

Store under Development-Conversations/YYYY-MM-DD/ in archive/build-by-build. Use unique batch names; never delete or overwrite original transcripts or builds. Corrections and late recoveries get separate files. Verify GitHub commit and file preservation before reporting success. Provide raw .txt links as well as the folder link.

Initial backfill:
- 2026-12-31/001-exchanges-01-05.txt
- 2026-12-31/002-exchanges-06-10.txt
- Historical/2026-12-23-to-31-recovered-excerpts.txt (partial; gaps marked)
- The next batch starts with the user's transcript-preservation request above.

Operational limitation: no verified automatic ChatGPT message-count trigger or full-chat export interface is available to this assistant. This is a standing development workflow, not an installed background task or a guarantee that prior conversations are retrievable. Count complete exchanges when the relevant conversation is visible; if continuity is lost, consult the latest archived batch and mark the gap. For complete historical transcripts, use an original user-provided account export or separately supplied chat text, rather than guessing. Review for credentials and unrelated private material before publishing to GitHub.

# fo4-assault-frame

types: [fo4-mod]

Before acting here, run context prep (once per session):

`python3 ~/Repos/Rhodes/scripts/memory/memindex.py ~/Repos/fo4-assault-frame`

Read each "Read now" doc and `docs/decisions.md` whole, read lookups only when the task matches, then start with `README.md`. Rules: Rhodes `docs/memory-system.md`.

All of this project's work lives here: `docs/handoff.md` (start there, rewrite it at the end of a session), `docs/values.md` (the numbers; the build reads it), `docs/roadmap.md` and the current version spec, `build/` (scripts), `papyrus/`. `work/` is git-ignored; renders, proofs and throwaway scripts go there, never `~/Downloads`. Rhodes holds only cross-project things (decisions, shared scripts such as `scripts/nif`, the memory system). Game assets and built plugins are never committed.

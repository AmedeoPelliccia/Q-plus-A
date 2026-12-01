# RIN-EWTW-PRP-001 — inputs of the research on `KNOT-EWTW-PRP-001`, with `SRC` and `MAS`

**Deposited:** 2026-12-01 · **Prefix:** `RIN`, research inputs: what a research record was built from, kept byte for byte. Defined in [CM-004 §2](../../../AMPEL360-KNOT-CM-004_Knowledge-Nodes-and-Units.md)

Inputs of the research records of 2026-12-01 on [the propeller at the cruise point](../KNOT-EWTW-PRP-001_propeller-at-the-cruise-point_2026-12-01.md) and on [mass, efficiency and heat of the chain](../KNOT-EWTW-PRP-001_mass-efficiency-and-heat-of-the-chain_2026-12-01.md): the reports on the briefs of issues 78 and 79, version 1.0, as relayed by the author. Their producer was not named to the reviewer. They cite public sources only; report 78 says it excluded an opinion of EASA that carries a mark. They hold the links to the sources, which the records do not. Neither is a research record or a figure of record; the records say what the review accepted from them.

Two scripts of the reviewer, for the three records of the same day, including the [record on drag](../KNOT-EWTW-AER-001_propeller-aircraft-drag-and-braced-wings_2026-12-01.md). `check_research_77_79.py` recomputes the arithmetic of the three reports from the figures they state, with no input from the web, and exits with an error if a figure fails. `screen_sensitivity_77_79.py` runs the tool of the screening at the working reference with the baskets of 2037, as the review record of 2026-11-24 does, and changes one input at a time; run it from the repository root.

| File | sha256 |
|---|---|
| `check_research_77_79.py` | `aa4bffd02350eb9550cd1be451693b327b34e2c9fbf5adef81ff4836e6862d05` |
| `eWTW-78_PRP_public-research_2026-12-01.md` | `add4095a09bacb26b292f92b765bb8cfaa1c3a99ff9e81008257acfead37867f` |
| `eWTW-79_PRP-SRC-MAS_public-research_2026-12-01.md` | `a13a7180cd2ab49eb777383cefbadeeacff210e6ded0b8408a3c6d505f16dff0` |
| `screen_sensitivity_77_79.py` | `253168e730d474ea1c00a03d1c51c847baef2fc25066ac66cb3087e4e7fc2564` |

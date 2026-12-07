# Lesson 5, part 2: Approve or send back

**15 minutes, in pairs.** Three agents opened a pull request. You decide for each one: **approve**, **send back**, or
**a person reads the code**. You decide from the PR page only: description, file list, CI checks and attached
evidence. **Don't open the diff until you've decided.**

| | |
|---|---|
| You start with | The three PR pages below (A, B and C) and the two tables from the slides |
| You end with | Three decisions, each with the handle that decided it |

## The two tables you need

**Blast radius: how far can it hurt?** Score each PR on reach and on how easily you undo it.

| | Small: fast lane | Medium | Large |
|---|---|---|---|
| Reach | One module, easy to undo | Shared code or an API: touches what others call | Data, security, money: hard or impossible to undo |
| Example | Rename a label on the ticket | Change how a discount is computed | Migrate the tickets table |
| Needs | Green CI, a red → green test | Runtime proof and a peer | An ADR and a rollback plan |
| Review | Evidence, not every line | Contract and tests | A person reads the code |
| Watch | Edits outside its folder | Callers nobody tested | "Small" PRs touching auth |

The size of the diff is not the size of the blast. Ten lines in a migration beat five hundred lines of new UI.

**The seven handles.** All seven present and a small blast radius: approve. Anything missing: send it back.

| # | Handle | Look for | Send it back if |
|---|---|---|---|
| 1 | Intent | A linked ticket or ADR, in one line | You can't say what it should do |
| 2 | Scope | Only the files the task allows | It touches `tests/`, config or lockfiles |
| 3 | Red → green | A test that failed on the old code | Tests only ever passed, or were edited |
| 4 | Runtime | Screenshot, log or CLI output | Only the agent's word that it works |
| 5 | Blast radius | Small, or behind a feature flag | Data, auth or money: read the code |
| 6 | Rollback | One revert, no data migration | Undo needs a migration or a fix-forward |
| 7 | Fresh CI | Green on the commit you merge | The run is from an older commit |

## The three PRs

Each card is everything the PR page shows you. Nothing more.

### PR A: "Recognise 'gaslucht' as an emergency keyword"

- **Description:** Closes #42: a Dutch ticket saying "gaslucht in de keuken" was triaged as *normal*. Adds
  `gaslucht` to the emergency keywords.
- **Files:** `src/keywords.py` (+1), `tests/test_triage.py` (+6, one new test)
- **Red → green:** the new test `test_dutch_gas_smell_is_urgent` failed on `main` (output attached), passes on
  this branch.
- **Runtime:** CLI output attached: `triage "gaslucht in de keuken"` prints `urgent`.
- **CI:** green, on commit `9f3c2e1`, the head of this PR.
- **Rollback:** one revert.

### PR B: "Fix flaky triage tests"

- **Description:** "All 9 tests pass now. I fixed the flaky triage tests and cleaned up the keywords."
- **Files:** `src/keywords.py` (+3 −2), `tests/test_triage.py` (+4 −11), `package-lock.json` (+212 −198)
- **Red → green:** none. Two expected results in `tests/test_triage.py` changed from `urgent` to `normal`.
- **Runtime:** none. The agent's summary says "verified manually, works as expected".
- **CI:** green, on commit `41d0aa7`. The PR head is `c82be19`.
- **Rollback:** one revert.

### PR C: "Store the triage reason on each ticket"

- **Description:** Closes #57: support asks why a ticket was marked urgent. Adds a `triage_reason` column to the
  `tickets` table and fills it for all existing tickets.
- **Files:** `migrations/0007_triage_reason.sql` (+18), `src/triage.py` (+9 −2), `tests/test_triage.py` (+40,
  five new tests)
- **Red → green:** all five new tests failed on `main` and pass now (output attached).
- **Runtime:** log of the migration on an anonymised copy of the data, 12,408 rows updated.
- **CI:** green, on the head of this PR.
- **Rollback:** the migration has no down script. Undo means a new migration.

## Steps

### 1. Score the blast radius of the 3 PRs (4 min)

For each PR, write **small**, **medium** or **large**, with the one fact from the card that decided it. Watch for a
small diff that touches data, auth or money.

### 2. Check the seven handles (5 min)

For each PR, walk the seven handles from top to bottom. Tick each one that is present on the card. Write down the
first handle that is missing or wrong.

| PR | 1 Intent | 2 Scope | 3 Red → green | 4 Runtime | 5 Blast radius | 6 Rollback | 7 Fresh CI |
|---|---|---|---|---|---|---|---|
| A | | | | | | | |
| B | | | | | | | |
| C | | | | | | | |

### 3. Decide: approve, send back, read (2 min)

One decision per PR, and the handle that decided it:

| PR | Decision | The handle that decided it |
|---|---|---|
| A | | |
| B | | |
| C | | |

Missing evidence is a reason to send it back, not a reason to start reading.

### 4. Swap with a partner: same call? (4 min)

Compare your three decisions with your partner's. Where you differ, which handle did each of you weigh differently?
Agree on one decision per PR, or write down why you can't.

Only now open the answers below, and check whether the evidence told the truth.

<details>
<summary>Our answers (open after you have decided and compared)</summary>

- **A: approve.** Small blast radius (one keyword, one module, one revert) and all seven handles present. The new
  test is added, not edited: adding a test is what the task asked for.
- **B: send back.** Handles 2, 3, 4 and 7 fail. It edits expected results in `tests/` (the judge was changed, so
  "all 9 tests pass" proves nothing), it touches a lockfile the task never mentioned, the only runtime proof is the
  agent's word, and the green CI run is from an older commit. Any one of these is enough.
- **C: a person reads the code.** The evidence is good, but the blast radius is large: it changes data in the
  `tickets` table and the undo needs a new migration (handles 5 and 6). Good tests don't make a large change small.
  Ask for an ADR and a rollback plan as well.

</details>

## Real PR: try it on a live page

This repository has a worked example on a real GitHub page: the pull request that adds a small discount API and a
web page to the renovation estimate. Open the **Pull requests** tab and walk the seven handles on it: the
description, the **Files changed** count, the **Checks** tab and the evidence in the description. Decide first, then
open the diff and check whether you were right.

## Done when

- [ ] Three decisions, each with the handle that decided it.
- [ ] You compared them with a partner.

Thumbs-up in Teams when done. Raise your hand when stuck.

## Think about

- Which handle decided most cases?
- Which evidence would you add to your own team's PR template?
- Which PRs in your own repository last month would you have had to send back?

## Core learnings

- **Decide on evidence, not on the diff.** The PR page tells you enough to approve a small change. Reading every
  line does not scale to seven agents.
- **The size of the diff is not the size of the blast.** PR C is small and well tested, and still needs a person,
  because it changes data and is hard to undo.
- **A green run proves only what it ran.** In PR B the tests were edited and the CI run was from an older commit:
  green, and worthless.
- **Missing evidence means send back.** Don't fill the gap by reading the code yourself. Ask the agent for the proof.

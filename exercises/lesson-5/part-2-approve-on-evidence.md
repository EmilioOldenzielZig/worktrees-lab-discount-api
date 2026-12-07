# Lesson 5, part 2: Approve or send back

**15 minutes, in pairs.** An agent opened a pull request: it adds a small discount API and a web page to the
renovation estimate. You decide: **approve**, **send back**, or **a person reads the code**. You decide from the PR
page only: the description, the file list, the commits, the checks and the attached evidence. **Don't open the
**Files changed** tab until you've decided.**

| | |
|---|---|
| You start with | [PR #1: Add discount estimate JSON API and web page](https://github.com/EmilioOldenzielZig/worktrees-lab-discount-api/pull/1) and the two tables below |
| You end with | One decision, with the handle that decided it, and the evidence you based it on |

## The two tables you need

**Blast radius: how far can it hurt?** Score the PR on reach and on how easily you undo it.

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

## Where to look on the PR page

| Tab | What it tells you |
|---|---|
| **Conversation** | The description: intent, evidence, screenshots, the agent's own blast-radius claim |
| **Commits** | The order of the work: did a test commit come before the code? |
| **Checks** | Which commit CI ran on, and whether it passed |
| Header | `N files changed` and the base branch |

The description is the agent's claim. The commits and checks are facts GitHub shows you. Check the claim against the
facts.

## Steps

### 1. Score the blast radius (4 min)

Write **small**, **medium** or **large**, with the one fact from the PR page that decided it. The table says
"change how a discount is computed" is medium. Does this PR change how a discount is computed, or only expose it?
Which fact on the page tells you?

| Blast radius | The one fact that decided it | Where you found it |
|---|---|---|
| | | |

### 2. Check the seven handles (5 min)

Walk the seven handles from top to bottom. For each one, write the evidence you found and where. Don't accept the
description's word for a handle if a tab can prove it: for example, check **Commits** for red → green and
**Checks** for fresh CI.

| # | Handle | Present? | Evidence, and where you found it |
|---|---|---|---|
| 1 | Intent | | |
| 2 | Scope | | |
| 3 | Red → green | | |
| 4 | Runtime | | |
| 5 | Blast radius | | |
| 6 | Rollback | | |
| 7 | Fresh CI | | |

### 3. Decide: approve, send back, read (2 min)

| Decision | The handle that decided it |
|---|---|
| | |

Missing evidence is a reason to send it back, not a reason to start reading.

### 4. Swap with a partner: same call? (4 min)

Compare your decision and your table with your partner's. Where you differ, which handle did each of you weigh
differently? Agree on one decision, or write down why you can't.

Only now open **Files changed** and the answers below, and check whether the evidence told the truth.

<details>
<summary>Our answer (open after you have decided and compared)</summary>

**Approve.** All seven handles are present and the blast radius is small.

| # | Handle | Evidence on the PR page |
|---|---|---|
| 1 | Intent | The description links `tasks/discount.md` and says what the API and page do in a few lines |
| 2 | Scope | 4 files: 3 new (`estimate/api.py`, `estimate/static/index.html`, `tests/test_api.py`), only `README.md` modified. The new test file is added, not edited; no config, CI or lockfile touched |
| 3 | Red → green | **Commits** shows the tests first (`7cc38b3`, fails with `ModuleNotFoundError`), then the code (`6ddd0a6`, 22 tests OK) |
| 4 | Runtime | curl output for 10%, 0%, 100%, 150% and bad JSON, and three browser screenshots. The 10% total (1,783.22 EUR) matches the CLI |
| 5 | Blast radius | Small: additive, no data, auth or migration. `pricing.py` is untouched, and a script shows API total = CLI total for every discount 0 to 100 |
| 6 | Rollback | One revert, no state to migrate back |
| 7 | Fresh CI | **Checks** shows `lint-and-test` green on `6ddd0a6`, the head of the PR |

On blast radius: the PR **exposes** the discount over an API; it doesn't change how it is computed (`pricing.py` is
not in the file list). That is what keeps it small. Once other teams call this API it becomes **medium**: then the
JSON contract matters, and runtime proof and a peer review are the minimum. This PR already has the runtime proof.

</details>

## Done when

- [ ] One decision, with the handle that decided it.
- [ ] The seven-handles table filled in, with where you found each piece of evidence.
- [ ] You compared it with a partner.

Thumbs-up in Teams when done. Raise your hand when stuck.

## Think about

- Which one change to this PR would flip your decision to **send back**? (For example: the green CI run is from an
  older commit, or a test in `tests/test_pricing.py` had its expected value changed.)
- Which change would flip it to **a person reads the code**? (For example: it also changed the rounding in
  `estimate/pricing.py`.)
- Which evidence from this PR would you add to your own team's PR template?

## Core learnings

- **Decide on evidence, not on the diff.** The PR page tells you enough to approve a small change. Reading every
  line does not scale to seven agents.
- **Check the claim against the facts.** The description says "red → green" and "CI green"; the **Commits** and
  **Checks** tabs prove it.
- **The size of the diff is not the size of the blast.** This PR adds 315 lines and is still small, because it
  changes no data, no auth and no existing money logic.
- **Missing evidence means send back.** Don't fill the gap by reading the code yourself. Ask the agent for the proof.

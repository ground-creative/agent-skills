# Changing an existing project

## Read before you write

Read in this order and stop at the first that answers the question:

1. The project's `README.md` — requirements, how to run it, which directory
   owns what.
2. The document it links for the area you are touching.
3. The whole file you are about to change.
4. A neighbouring implementation of something similar.

If the README and `docs/` do not explain the structure, do not write the
docs yourself: open one `Change:` card — the Reviewer writes the standards
docs and the README specs and answers on the card with what was written and
where, then you correct the code to match them (see *Work flow* step 1 of
[SKILL.md](../SKILL.md)). Then continue the change.

## Search before you add

| Before adding | Search for |
| --- | --- |
| a helper or utility | the operation itself |
| a route or page | the URL path and the route table |
| a translated string | the key, and the sentence in another language |
| a CSS class or component | the visual role |
| a config key | the value, by name |
| a constant or limit | the number, and where it is documented |

Use the copy you find; if it is wrong, fix it there. Add nothing that already
exists.

## Make the change

1. Make the smallest change a Reviewer can follow as one thing.
2. Leave everything the task did not name exactly as it is.
3. Match the naming, error handling and return style of the file.
4. Update the document that lists anything you add — config key, route,
   required step — in the same commit. Do not write standards docs or rewrite
   the README; that is the Reviewer's job. If the docs do not say how to do
   something, open one `Change:` card and wait for the Reviewer.

## Verify

1. Write the test for what you built; name it in the README or `scripts/` so it runs with the project's checks.
2. Run the check for what you touched: a syntax check, your test, the one page.
3. Run the project's own checks, as its README or `scripts/` names them.
4. Read your diff back.
5. If a check fails for a reason outside your change, do not fix it here. Say so
   in the commit message, then take that fix through *Work flow* step 2 as its
   own change.

## A different job

Name it and finish the current change first: a bug the task did not mention, a
refactor, a dependency upgrade, a missing test. Then take it through *Work
flow* step 2 like any other change: on the card list, a card; not on it, a
commit.

## Never

- Restructure working code to fit a change.
- Add a second home for something that has one.
- Rebuild a page, component or helper that exists because you did not find
  it.
- Change formatting, quotes or ordering in a change about something else.
- Leave documentation describing the previous behaviour.
- Fix an unrelated bug in the same change.
- Declare the work done without running the project's checks.
- Rewrite someone else's work because you would have written it
  differently.
- Call "looks right" or "should work" verification.

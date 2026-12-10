# Changing an existing project

The code already has a shape. Your job is to change as little of it as the task
requires, in the place it already belongs.

The failures this prevents are the expensive ones: restructuring working code to
make a change easier, adding a second place for something that already had one,
and rebuilding a page that already existed because nobody looked.

## Read before you write

In this order, and stop at the first that answers your question:

1. **The project's `README.md`.** Requirements, how to run it, the map of which
   directory owns what, and the rules specific to this project.
2. **The document it links for the area you are touching.** Projects here keep
   their structure rules in `docs/` or the README. That document is the contract;
   this skill is not.
3. **The file you are about to change** — the whole file, not the first screen.
4. **A neighbouring implementation.** Whatever already does something similar in
   this codebase is the pattern to follow, over any preference you brought with
   you.

If the README does not explain the structure, say so and stop before adding code.
A project nobody can explain is a project where every change makes the next one
harder.

## Search before you add

Every one of these already exists somewhere, or should not be created:

| Before adding                    | Search for                                |
| -------------------------------- | ----------------------------------------- |
| a helper or utility             | the operation itself — it is often there  |
| a route or page                 | the URL path, and the route table         |
| a translated string             | the key, and the same sentence in another language |
| a CSS class or component        | the visual role, not the page it is on    |
| a config key                    | the value itself, by name                 |
| a constant or limit             | the number, and where it is documented    |

Adding a second copy of something that exists is the failure rule 4 in the skill
exists for. When you find the first copy, use it; if it is wrong, fix it there.

## The change itself

**Smallest coherent change.** The one that does the job and is reviewable as one
thing. Not the smallest number of lines — the smallest change a reviewer can
follow.

**Preserve what you did not come to change.** Other people's work, formatting you
disagree with, unrelated TODOs, a function that could be tidier. Every one of
those in your diff is a line a reviewer has to check for a reason that has nothing
to do with the task.

**Match the code around you.** Its naming, its error handling, its way of
returning a failure. Your preference loses to the file's existing convention —
consistency in a codebase beats correctness in a corner.

**Leave a trace in the right place.** If the change means a new config key, a new
route, a new required step, the document that lists those gets the addition in the
same commit. Documentation that describes the old behaviour is a bug you created.

## Verify before you finish

Narrowest check first, then the project's full set:

1. The check for the thing you touched — a syntax check on the file, the single
   test, the one page.
2. The project's own checks, as its README or `scripts/` names them.
3. Read your own diff back.

A passing command is verification. A page that "looks right" in a browser is not,
and neither is "it should work" — that is a hypothesis, not a result.

If a check fails for a reason unrelated to your change, that is worth reporting,
not worth quietly fixing inside this task.

## Things that are a different job

Say so, and finish the current one first:

- a bug you noticed that the task did not mention;
- a refactor the code would benefit from;
- a dependency that should be upgraded;
- a test that should exist but does not.

Bundling any of these makes the change harder to review and impossible to revert
cleanly.

## Never

- Restructure working code so your change fits more neatly.
- Create a second location for something that already has one.
- Rebuild a page, component or helper that already exists because you did not find
  it.
- Change formatting, quotes, or ordering across a file in a change about something
  else.
- Leave the documentation describing the previous behaviour.
- Fix an unrelated bug inside the same change.
- Declare the work done without running the project's checks.
- Rewrite someone else's work because you would have written it differently.

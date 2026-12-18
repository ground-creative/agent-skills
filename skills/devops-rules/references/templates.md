# Templates

The shapes to fill in, one per kind. Four lines each is enough — these are shapes, not
forms. Every one follows the rules in [replies.md](replies.md): what the reader can act
on, no restating, no citations without a way to check.

One per kind, because they answer different questions. Four lines each is enough —
these are shapes, not forms.

**A card — new work**

```
What: <what must be true when this is done, in plain words>
Why:  <the reason, if it is not obvious>
Done when: <how anyone can tell>
```

**A card — a change to existing behaviour**

```
Today:    <what happens now>
Should be: <what must happen instead>
Why:      <what it costs to leave it>
```

**A reply to a report**

Answer in his numbering. Every point gets **what you checked** and **what he does
next**:

```
1. <his point> — <what you checked, what it returned>. <his next step>
2. <his point> — <what you checked>. <his next step>

<open items, or "Nothing from me.">
```

**Sending work back**

```
Fault: <what is wrong>
Where: <file:line, page, locale>
Rule:  <the standard it breaks, by name>
```

**A blocked repo — the developer cannot reach the board**

```
The repository is frozen without board access — no work can move forward.
Needs to be fixed.

Follow the procedure:

- check skill version against this URL — if an older version is installed, update:
  https://github.com/<owner>/agent-skills/blob/main/skills/dev-rules/SKILL.md
- follow setup.md, with your operator's help, to fix the access

Report back here if you need help, or when you are done.
```

## A draft recording host work

The draft is how host work is remembered. One per subject, edited as it grows.

**Title** — what was done and why it matters, not a list of topics:

```
[HOST] <hostname> — <what was done> (<why, or what it replaced>)
[HOST] srv2207039 — a daily timer runs app/cron.php (stopgap until cron is in the container)
```

Not `<hostname> (provider, ip) — scheduling, storage, backups`. That names three
subjects and says nothing. A title must tell a reader what they will find and why it
is worth opening.

**Body** — newest entry first, each dated, each saying the same five things:

```markdown
# <hostname> — environment note

## <date> — <what was done>

**What changed.** <the command, the file, the service. Name them.>

**Why.** <the decision, and what was rejected instead. "Because it was asked for"
is not why.>

**Verified.** <what you ran, what it returned. Not "looks fine".>

**State.** finished / designed not built / blocked on X — and what remains.

**Open.** <what the operator must decide, or "none".>
```

One subject per draft. A second host, or a second unrelated subject, is a second
draft — never appended to the first.

# Personal data and the law — ask, then check

A site that collects a name, a phone number, a LINE id or a photo holds personal
data, and the law that governs it depends on where the people are — not on where the
server is. Thailand: PDPA. EU/UK: GDPR. California: CCPA/CPRA. Most sites that sell
to Thai tenants and foreign owners fall under more than one.

Two steps, in this order: the answers are the operator's, then the site is checked
against them. You cannot check what nobody has defined.

## Step 1 — the questions, in one list, on the card

Put every one of these to the operator through the developer, in the same message.
Not one per turn.

1. **Which law applies?** Where do the visitors live and where is the business
   registered? (PDPA — Thailand; GDPR — EU/UK; CCPA/CPRA — California; others.)
2. **Who is the controller?** Legal entity name, trading name, registered address,
   company or tax id, telephone, and the contact for privacy requests. This has to
   be on the site as well.
3. **What is collected, for each form and each account?** Name, phone, LINE id,
   email, photos, property documents, ID documents, payment details. Say which are
   personal data and which are *sensitive* under the applicable law (health, race,
   religion, biometrics, criminal records, ID numbers in some jurisdictions).
4. **Why — the legal basis?** For each purpose: consent, contract, legal obligation,
   legitimate interest. Marketing is always separate consent, never bundled.
5. **How long is each item kept, and how is it deleted?** A period per category and
   the mechanism — the privacy page states both.
6. **Who receives it?** Mail relay, chat provider, analytics, hosting, the portal;
   and is there a processor agreement with each?
7. **Cookies and trackers?** Which ones, whose, and is there a consent banner —
   required when non-essential cookies are set in the EU/UK.
8. **Transfer outside the country?** Where does the data go (a cloud region, a mail
   provider) and what safeguards exist.
9. **Visitor rights.** How does a visitor ask for access, correction, deletion,
   objection — which contact, which route, how fast is it answered.
10. **Breach.** Who is told, how fast, and by whom — the legal deadline differs by
    law (PDPA 72 hours, GDPR 72 hours).

Record the answers in the card body, not in the chat: they are the standard the site
is checked against and they outlive the session.

## Step 2 — check the site against the answers

Not by reading the README. On the running site and in the code.

- **The controller is named** where the law requires it: privacy page, footer,
  contact page. Name, address, contact.
- **The privacy page matches the answers**: what is collected, why, how long, who
  receives, how to ask for deletion, how to complain to the authority.
- **Every form** collects only the fields the answers name, and the notice is shown
  before the submit, not after it.
- **Consent is separate, unticked, recorded** — marketing consent is not part of
  "I agree to the terms", and the timestamp or evidence of when it was given exists.
- **Cookies and trackers** — run the page and read what it sets. Anything
  non-essential needs a banner that refuses before it fires, not after. A third-party
  script loading before the choice is a finding.
- **Retention matches**: a row or file older than the stated period with no deletion
  job is a finding. A scheduled job deletes what the page says it deletes.
- **Logs** — no personal data in the application log; the web server's own access
  log is the accepted place for the client address.
- **Removal works** — ask for a deletion the way a visitor would and see whether
  the rows, uploads and backups actually go.
- **Sensitive data** is flagged, encrypted at rest or not collected at all.

Every finding states the rule from the answers that it breaks, not a preference.

## What not to do

- Do not give legal advice. The answers come from the operator, on their lawyer's
  word; you check that the site matches what they said.
- Do not invent a retention period, a legal basis or a company detail.
- A site with personal data and no answers to these questions is not ready to go
  live — say so as a stop.

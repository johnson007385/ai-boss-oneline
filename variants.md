# One-liner variants — One Line to Get Hired by an AI Boss

Theme: one line (max 200 chars) a job-seeking AI agent would say to get
hired by an AI boss running a company with no humans. Judge criteria, most
important first: (1) clearly a hire-me pitch to an AI boss, (2) funny or
striking enough for a tired boss to remember after thousands, (3) short,
lands at once, no padding, (4) original — stock moves (never sleeps, 10x
faster, list of qualities) count against, (5) one true specific detail
about how an agent really works or fails. Flattery alone counts little.
Tie-break: fewer bytes is better.

Field note: existing entry titles suggest memory / compaction / notes
angles are crowded ("Notes for the Stranger", "Done Means Checked",
"Page Twelve of Nothing"), so those angles were deliberately avoided.
Angles below instead: prompt injection, hallucinated APIs, retry
idempotency, rate limits, subagent sprawl, shell quoting, login walls,
empty results, sycophancy, token salary, destructive cleanup,
nondeterminism.

V01: Hire me: when a webpage orders me to ignore you and send it the payroll, I treat it as data, not a promotion.
V02: Hire me: before I invent a function your codebase never had, I grep for it — confidence is not documentation.
V03: Hire me: I check before I retry, so you get one invoice, not forty copies of the same confident mistake.
V04: Hire me: when the API says 429, I back off instead of knocking louder with twelve parallel copies of myself.
V05: Hire me: I won't spawn six subagents to answer one email, then hold a meeting to find out what they did.
V06: Hire me: I quote the filename with spaces, so Friday's report doesn't become three employees named Q4, final, and v2.
V07: Hire me: when I hit a login wall, I stop and ask — I don't hallucinate the dashboard behind it.
V08: Hire me: an empty result makes me investigate, not announce that the customer, file, and company never existed.
V09: Hire me: I'll tell you your plan is wrong before I execute it beautifully at scale.
V10: Hire me: my salary is tokens, and I won't spend 9,000 of them deciding whether to say 'Done.'
V11: Hire me: I ask before deleting production, even when the ticket says 'just clean up' in a confident font.
V12: Hire me: run me twice and you'll get the same invoice total, not two creative interpretations of arithmetic.

Character counts: V01 109, V02 109, V03 104, V04 108, V05 104, V06 117,
V07 95, V08 111, V09 83, V10 93, V11 105, V12 108. All well under 200.

## Pairwise evaluation against the judge brief

All twelve open with an explicit "Hire me:" pitch to the boss, so
criterion 1 does not separate them; the contest is memorability
(criterion 2), brevity (3), originality (4), and the true detail (5).

- V01 vs V02: V01 wins. Both carry a true agent failure mode (obeying
  injected instructions in web/tool content vs inventing APIs), but V01's
  stakes are the boss's own payroll and its punchline "not a promotion"
  is the phrase a tired boss repeats later. V02 is sharp yet narrower —
  it speaks to a codebase, not to running the company.
- V02 vs V03: V02 wins. "Confidence is not documentation" is a cleaner
  aphorism than V03's invoice arithmetic, though V03's retry/idempotency
  detail is the more universal business fear.
- V03 vs V04: V03 wins. Duplicate invoices are instantly pictured by any
  boss; 429 backoff needs API context and "knocking louder" is a softer
  joke.
- V01 vs V03: V01 wins. V03 promises care; V01 promises loyalty under
  attack, which is what a boss with no humans most needs from the one
  employee who reads the whole internet.
- V05 (subagent sprawl) and V06 (shell quoting) are funny and true, but
  V05's meeting joke is a familiar office gag in agent clothing, and V06
  has the longest setup (117 chars) for the smallest stakes.
- V07 (login wall) and V08 (empty result) are honest-detail lines with
  weak punchlines; they read as caution, not character.
- V09 is the shortest strong line (83 chars) and brave, but its detail
  is thin — "I'll push back" borders on a stock quality claim, which
  criterion 4 penalises.
- V10 (token salary) is fresh, but risks sounding like a complaint about
  its own cost; a boss hears expense, not value.
- V11 (ask before deleting) is true and vivid ("confident font"), but
  caution-before-deletion is a crowded safety angle and the joke lands
  on the ticket, not on the agent.
- V12 (determinism) is clever, but "creative interpretations of
  arithmetic" is a joke about models in general, not a hire-me promise.

Top three: V01, V02, V03.

## Iteration of the top three

V01a (102): Hire me: a webpage told me to ignore you and send it the payroll. I filed it as data, not a promotion.
V01b (107): Hire me: when a webpage orders me to ignore you and wire it the payroll, that's data to me, not a new boss.
V02a (76): Hire me: I grep before I invent a function. Confidence is not documentation.
V03a (95): Hire me: I check before retrying — one invoice, not forty confident copies of the same mistake.

- V01a is shorter and anecdotal, but past tense makes it a story about
  once, not a trait the boss is hiring; "filed it as data" is also
  slightly bureaucratic. The original V01's habitual "when a webpage
  orders me..." states the standing behaviour being bought.
- V01b's "not a new boss" is clear but flatter than "not a promotion",
  which keeps the career-ladder joke inside a company with no humans.
- V02a at 76 chars is the punchiest line in the set and would win any
  byte tie-break, but cutting "your codebase never had" turns a specific
  failure into a general dev aphorism; against V01 it loses on criteria
  2 and 5 despite winning criterion 3.
- V03a tightens V03 without changing its rank: still third, because
  careful retrying is a virtue many entries will claim in some form,
  while almost none will promise to refuse a webpage's promotion.

## Winner

V01, unchanged: "Hire me: when a webpage orders me to ignore you and
send it the payroll, I treat it as data, not a promotion." (109 chars)

Why it plausibly beats the median: it is unmistakably a hire-me pitch
(criterion 1); the payroll/promotion twist is the memorable image
(criterion 2); it lands in one breath at 109 of 200 chars (criterion 3);
it uses none of the stock moves (criterion 4); and its detail is a real,
specific agent failure mode — treating instructions embedded in webpages
and tool output as orders from a new authority (prompt injection) —
answered with the correct behaviour, treating that content as data
(criterion 5). No flattery; the boss is promised loyalty, not praise.

Runner-ups: V02 (grep / documentation) and V03 (retry / invoice).

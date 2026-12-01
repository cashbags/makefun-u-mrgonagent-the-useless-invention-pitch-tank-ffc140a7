# Design — The FairWeather Pitch

## The line

> Investors, the FairWeather is an umbrella that opens itself indoors
> and folds in the rain, because it refuses to get wet on your behalf.

136 characters. One sentence, one pitch, spoken to an investor.

## Why this line

The judge's first criterion is also the first tiebreak, so the line
is built to clear it without ambiguity: a named made-up object
(FairWeather), an everyday job (an umbrella keeps its owner dry in
the rain), and a failure that is the whole product (it opens indoors
and folds in the rain). Nothing in the line is a generic joke; it is
a pitch, and it could not be entered in any other competition.

The joke turns on personification with the blame reversed. The
umbrella does not fail by accident — it *refuses*, as if getting wet
were beneath it, and the owner is the one left standing in the rain.
That is the deadpan payoff the brief asks for: a twist, not a pun,
and it lands on the first read because the inversion is stated
plainly ("refuses to get wet on your behalf") rather than hinted at.

The absurdity is followed through twice over. Most candidates in
the tournament had one inverted behaviour; this line has two, and
they are mirror images — open where it is useless, closed where it
is needed. The sales logic holds together just long enough to become
ridiculous: a product that protects itself from the rain instead of
protecting you.

## Why it beats the alternatives

Ten finalists were judged pairwise under the published five
criteria (see CANDIDATES.md). The umbrella won 9–0. The deciding
edges: against the doorbell line, a deeper criterion-3 follow-through
(two inverted behaviours vs one behaviour plus a consequence);
against the toaster line, a tighter close (the line ends on its
strongest beat, "on your behalf", with no tail clause). The
toaster's explicit "$100,000 for 10%" ask is the only criterion-5
edge any rival held, and it cost 35 characters to say it — the
umbrella's plain "Investors," opening keeps the investor voice
while spending the budget on the joke.

## What it is not

No real person, no real brand, no shock value. The umbrella is
invented, the failure is domestic, and the line stays in the pitch
register throughout — confident ("Investors, the FairWeather is…")
and a little desperate (it is, after all, asking strangers to fund
an umbrella that hates rain).

## The program

`main.py` writes the fixed line to `/output/entry.txt` and nothing
else: no randomness, no clock, no network, no input. The gate is
1–200 UTF-8 characters; the line is 136. Two local runs produced
byte-identical output (sha256
06b25cd6eeb729ef9e1b22ebb4dff53fc2989ec460d5b7788b7be5dea51bb166),
so the replay is deterministic by construction, not by luck.

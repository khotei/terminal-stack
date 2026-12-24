# The note's format

## Contents

- A note: one topic, one file
- A chapter of a series
- The other pages of a series
- Steps, recalls, studies
- Language
- Limits

The headings and labels are in the note's language; the marks (`> [!question]-`, `### N.`) are
fixed, since the scripts read them. The example shows every block in place.

## A note: one topic, one file

In this order:

1. `> [!question] <Try first, 1 minute>`: two or three numbered questions the reader wants to answer
   and is likely to miss. The text answers each of them.
2. `## <The whole note on one map>`: `![[<prefix>-karta.png|680]]`, then the walk in 2–5 sentences:
   each place in bold, its number in brackets.
3. `## <Gist>: <the main thought>`: up to 130 words. A reader who stops here has the idea.
4. Chapters, `### N. <Object>: <the chapter's thought>`:
   - one question in italics on its own line, the hook;
   - the picture;
   - the thought in 2–5 sentences: the mechanism, why it is so, one living example;
   - `🔬` one study, two at most, a phrase or two each, with its limits;
   - `**<Steps>**`: 3–5 numbered steps in plain words, forks as "if … → …";
   - `> [!question]- <Recall>: <question>?` and the answer in one or two sentences.
5. `## <One case>`: one story through all the chapters, a table: place, question or action, what
   came of it. Close with what would have happened without it.
6. `## <The map from memory>`: `![[<prefix>-karta-pustaya.png|680]]`, the request to name the places
   (by hand on paper is better), `> [!success]- <Check>` with one numbered line per chapter, then
   `- [ ]` dates: tomorrow, in 4 days, in 2 weeks, in a month on a case of one's own.
7. `## <Rhythm>`, only when the topic asks for regular action: 3–6 checkboxes.
8. `## <Limits>`: 2–4 points: where it does not work, what is contested, safety.
9. `## <Links>`: 1–3 sentences that say why each linked note is worth opening.
10. `> [!quote]- <Sources>`: only what the text uses.

## A chapter of a series

The start page holds the map, so a chapter opens at once:

1. the question callout, whose first question reaches back to an earlier chapter; 2. the gist, `## <Gist>: <thought>`; 3. two to four `### N.` parts as above (a
table may stand in for the steps); 4. `## <From practice>`: 3–5 points no textbook has: what people
who did it regret, where they disagree, what it costs; 5. `## <In your stack>` or the like: the idea
in the reader's tools; 6. `## <On your projects>`: the reader's own project, the running case, and one
task to do now, with a sign that it worked; 7. back, next and template links; 8. the sources.

## The other pages of a series

Make those the reader needs; a book on a method usually needs all.

- **Start here:** the map and the walk; "Where to go" by situation ("a first call tomorrow → …"),
  not by topic; the table of chapters with one thought each; a plan by weeks and an evening
  ([learning-science.md](learning-science.md#an-evening-with-one-chapter)); the blank map.
- **The working process:** the page used at work. Each step: why, the question to ask, what to do,
  what stays on paper, when to stop, which chapter explains it. Give sizes (a toy, one's own
  product, a client's project) with the steps each size may skip.
- **A worked case:** one job through every step, with questions before each answer so the reader
  works it out. Say in the first lines that the case and its numbers are invented.
- **Mixed cases:** 8–15 short situations from all the chapters, shuffled. The reader names the
  principle and says why, then opens the folded answer. A chapter's own examples cannot teach this
  choice, since its title gives the answer away.
- **Templates:** blanks to copy, each with one filled line as a sample.
- **The conversation:** when the topic is used with other people, the words: opening questions, the
  answer to the hard question, when to say no.
- **Cards:** made by the script, never by hand.

## Steps, recalls, studies

- A step starts with a verb and can be done today. "Understand the domain" is a wish; "ask for the
  last case that went wrong" is a step.
- A recall asks for the thought, not for a word from the text: "why is 8–10–12 a bad test?", not
  "who ran the 2–4–6 study?".
- A recall answered by a line two inches above tests copying. Put the thought into a new situation:
  "the service is slow and you are about to speed up the queries; what do you ask first?"
- Try each step on a case of your own. Where it says "change the goal", show the changed goal.
- Two notes never ask the same question; the card script refuses it.
- A study carries its limit: a small sample, a correlation, a failed replication, a practitioner's
  experience. When practice has no research behind it, say that. Give the half that spoils the story
  too: "on easy material it was the other way round".
- An invented case is called invented in its first words, and its ending promises nothing.
- The place works in the chapter: a sentence says what the compass or the wall does to the idea. A
  place that is only a label is forgotten first.
- Say algorithms in words. Code stays only when the note teaches code (`--code`).

## Language

Write as to one smart friend, informally where the language has the choice.

| Rule | How to check |
|---|---|
| Short connected sentences, one thought each | the checker marks sentences over 32 words |
| A term is explained in 2–4 words where it first appears | search for its first use |
| The living case before the definition | the first sentence of a part names a person or a thing |
| No stock phrases, no "not just X but Y", no aphorism closing a paragraph | the checker's `~`; read the last line of each part |
| Dashes are rare | the checker's `~` |
| No praise of the topic and no promise of results | delete the sentence; if nothing is lost, leave it out |

Before → after:

- «Агрегат обеспечивает консистентность границ транзакций.» → «Заказ сохраняют целиком или никак.
  Такую группу зовут Aggregate.»
- «It is important to consider boundary conditions.» → "Ask what happens when the client never answers."

## Limits

| Part | Words |
|---|---|
| a note of 4–8 chapters | 1,000–2,000 |
| a chapter of a series | 650–950 |
| start, case, conversation, templates | 500–900 |
| the working process | up to 1,100 |
| a gist | 130 |
| a chapter inside a note | 110–190 |

The limit is a ceiling. Over it, cut the second example, then the second study, then repeated
thoughts. Never cut a warning about health or safety, or the owner's own facts. When shortening an
existing note, take facts only from it, carry every caveat over, and keep the long version as
`<Name> (<full>).md`, linked from the short one.

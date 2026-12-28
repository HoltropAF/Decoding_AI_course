# How a chapter is built

Every module is written as a chapter of a small textbook, but one written by a
colleague, not by a committee. This page is the recipe. Use it when you edit a
chapter or write a new one, and give it to an AI assistant if you ask one to
help ("follow `course/chapter_recipe.md`").

---

## The order of a module

Each module in the dashboard follows the same route:

| Step | What it is | Where it lives |
|------|-----------|----------------|
| 1. **Chapter** | The story: background, ideas, examples. Read this first. | `module_XX/README.md` |
| 2. **Extra reading** *(only if needed; called* Examples *in Modules 7 and 9)* | Optional pages that go deeper, templates and reference files, example skills and agents. Information everyone needs belongs in the chapter itself, not here | `module_XX/docs/`, `templates/`, `course/*.md` pages, … |
| 3. **Try it** | An invitation, not an assignment: something to play with for 10–20 minutes in a chat assistant or on paper, nothing to install, always on public or synthetic data. The chapter is complete without it | The `## Try it: <title>` section of the README |
| 4. **Self-check** | A deck of flashcards (the knowledge check and the misconceptions) and a few questions to talk over | `module_XX/self_check.md` |
| *(Slides, optional)* | The same ideas in slide form. Not a step in the bar: linked from "Looking ahead" | `module_XX/slides.md` |
| 5. **Wrap-up** | The done-when checklist of what you understand now, your saved notes, and new notes | Saved in your browser |

Module 1's chapter opens with the plain-language foundations (what AI is, how
an LLM is made, why it makes things up) for anyone who's new to all of it.
The basics each later module needs are explained right where it needs them.

The dashboard takes the `## Try it: …` section out of the chapter and shows it
in the Try it step, so reading and trying stay separate. On GitHub you still
see the whole README.

The course is informational: people read it to understand AI and to
question it, not to learn to operate tools. Reading is the course; trying
things is welcome and never required. A reader with nothing but a browser
must be able to follow every chapter, and one with a chat assistant, or
pen and paper, every Try it. So when you're unsure whether to add a task
or a question, add the question.

---

## The shape of a chapter

1. **Title**: `# Module N · Title`.
2. **Opening**: one to three paragraphs of story. A situation from lab life
   that this chapter is about. No bullet points yet.
3. **"In this chapter" box**: a blockquote starting with `**In this chapter**`:
   what you'll learn (3–5 points), how long it takes, and what you need.
   Reading needs nothing at all beyond the dashboard, plus earlier modules
   where that matters; say so, and never ask for an installation. Give an
   honest reading time: count the words (150 to 200 a minute for this kind
   of text). Mention the Try it as an optional extra ("and ten to twenty
   minutes more if you want to try things"), and time it by going through
   it yourself.
4. **Parts and subsections.** A few main parts (`## 1. What is AI?`,
   `## 2. How does it work?`, …) are the toggles in the dashboard and the
   entries in the sidebar. Inside each part, subsections (`### …`) carry
   question-style titles that read as a flowing list. Each part:
   - starts with a sentence or two explaining *why* it matters, and picks up
     the question the previous part left open, so the chapter reads as one
     story with a running example;
   - is written as running prose: no paragraphs that open with a bold label,
     and as few bullet lists as possible;
   - contains at least one example from our own work (RNA-seq, lipidomics,
     dendritic cells, ENCORE projects), and introduces any example (such as
     AlphaFold) before relying on it;
   - includes a short piece of history where it helps: where an idea or
     word came from, and how we got here;
   - has one or two **Pause and think** questions with a hidden answer;
   - ends with one **In short** box of three or four bullets, for the whole
     part rather than for every subsection.
5. **Summary and what's next**: the last numbered part
   (`## N. Summary and what's next`), with two subsections. `### Chapter
   summary` retells the chapter in story form in a few paragraphs, then gives
   the key points as a list. `### Looking ahead` is one paragraph on how the
   next module builds on this one, and a link to the slides: "Prefer a quick
   recap first? There are [slides for this module](slides.md)."
6. **Try it**: `## Try it: <title>`, the last `## ` section of the README.
   See *Try it*, below.

Aim for 3,000–6,000 words per chapter. That's 20–40 minutes of reading
at 150 words a minute.
Long is fine, as long as it reads like a story and not like a list of facts.
When a chapter grows well past that, split it into two modules instead of
asking for a longer sitting.

---

## Try it

Every chapter README ends with a section headed `## Try it: <title>`. It
must be the last `## ` section of the file, because the build takes it out
of the chapter and shows it in the Try it step. It is an invitation, not
an assignment: something the reader can play with for 10 to 20 minutes, if
they feel like it, in whatever chat assistant they may use for work, or on
paper, with nothing installed. Its job is to let the reader see one idea
from the chapter happen, or to try out one judgement the chapter taught.
The chapter has to be complete without it, so nothing the reader needs to
understand may live only here.

A good Try it asks the reader to look critically at something: critique a
prompt and improve it, read a sample configuration file and say what it
could reach, review an agent's instructions and its report, sort ten
examples into the data classes, find the invented citation among five. Ask
for a prediction before each step ("write down what you expect"), because
a prediction made in advance teaches more than an answer read afterwards.

Write it like this:

- Open with a sentence or two that invites: what the reader can play with,
  that it takes ten to twenty minutes, that nothing has to be installed,
  and that the chapter is complete without it.
- Give a handful of numbered steps. Include the exact text to type, and
  the material to work on (a gene list, a config file, a sample report) in
  the section itself or in a file the dashboard shows, so nothing has to
  be downloaded or run.
- Use public or made-up data only, and say so.
- Offer a way to do it without any assistant (*On paper*), for readers who
  have no approved tool at hand.
- End with a sentence about what the reader will have seen, or one or two
  questions to take to the group. No "Done when" line, nothing to hand in,
  and no wording that sounds like homework ("you must", "complete all
  four").

Anything that needs a terminal, Python, Node.js, Docker, a coding agent
such as Claude Code, an MCP server or a model on the reader's own computer
does not belong in the steps. If it is worth offering, put it in one short
paragraph at the very end, under the bold words **Going further**, and
make clear that it is optional. Keep it to what to try and where the files
are; point to the Extra reading page *Local models, one step further*
(`course/local_models_further.md`) for running a model locally, and don't
repeat install instructions in the module. Check every command in it
against the vendor's current documentation and date it, because this is
the part of a module that goes out of date first. At most one such pointer
per module.

## The self-check

The self-check is for the reader, and it follows the same idea. Its
`## Done when` list says what the reader understands now, not which tasks
they completed: three or four items of the form "You can explain …", "You
know …" or "You could tell a colleague why …", drawn from the module's
learning objectives and key points. No item may require having tried the
Try it, filled in a table or installed anything. Every item ends with a
hidden marker, `<!-- checklist:ID -->`, whose ID starts with the prefix
the file already uses (for example `<!-- checklist:m3-4 -->`; the prefix
is the module's storage id, which is not always its number). Readers' ticks are stored under that
marker, so an item keeps its marker when you reword it and the idea stays
the same, a new or substantially different statement gets a new marker,
and a marker is never reused for a different statement, not even one that
was retired.

How the file appears on screen: each bold question with its `<details>` answer becomes a flashcard, and so does each row of the misconceptions table (as "True or not?"). The critical questions are listed under the deck, three at first. The learning objectives are not shown on this page, and the mini-experiment appears in the Try it step as "Measure it (optional)". So keep answers short enough to fit a card, and write each misconception as something a person would say.

The `## Mini-experiment` section stays in every self-check (the build
reads the heading and its `**Question.**` line), and it is optional: an
offer for people who like to measure things. Say so in its first sentence.
It keeps its shape (a question, a hypothesis written down first, a small
number of runs, a table to fill in if you like, and what the numbers can
and can't show), and the runs are prompts in a chat assistant, counted by
hand. The learning objectives, the knowledge check, the critical questions
and the misconceptions must make sense to someone who only read the
chapter.

---

## The boxes, and how to write them

The dashboard gives each kind of box its own colour. Start the blockquote with
the bold label shown here and it is styled automatically.

| Box | How to write it | Use it for |
|-----|-----------------|-----------|
| In this chapter | `> **In this chapter**` | The opening overview |
| Concept | `> **So what is a …?**` | Explaining a term that the text needs |
| Tip | `> **Tip:** …` | A practical trick |
| Coffee note | `> **Coffee note:** …` | A light aside, an anecdote, a bit of honesty |
| It's okay | `> **It's okay:** …` | Reassurance: "it's okay if this feels like a lot" |
| Watch out | `> **Watch out:** …` | A common mistake or a risk |
| In practice | `> **In practice: <title>.** …` | A use case: a real situation, what to do, and what to check before you accept the result |
| In short | `> **In short**` followed by bullets | The end of each section |
| AI-researched | `> **AI-researched · current information (checked <date>)**` | Facts that change quickly and were found by an AI search |

### Pause and think

A question for the reader, with the answer hidden until they click. Write it
in HTML so it can be folded. Keep the blank lines: they let you use Markdown
inside.

```html
<details class="think"><summary>Pause and think: why would a model invent a gene that isn't in your list?</summary>

Because it predicts what a plausible answer looks like, and plausible pathway
lists usually contain more genes than yours...

</details>
```

The read-aloud button reads the question and then says the answer is on screen;
it reads the answer only if you've opened it.

---

## Figures and their colours

Every figure uses the same colours for the same roles, so readers learn
them once. The dashboard turns each colour into its dark-mode partner
automatically, so only use these:

| Role | Fill | Outline |
|------|------|---------|
| The model | `#0f5b6b` (white text) | none |
| The app, the system, neutral steps | `#d5e7ea` or `#e2ecea` | `#8fb2b9` / `#9fb3b8` |
| You, and the thing to notice | `#f6e4d2` | `#d9a576` or `#b8641d` |
| Files, rules and instructions | `#cfe3d6` | `#8bb89a` |
| Data and tool output | `#efe9f4` | `#b9a7cc` |
| Warning or the full-window box | `#fff6ea` | `#d9a576` |
| Plain items | `#ffffff` | `#9fb3b8` |

Text is `#1d2b36`, secondary text `#55676d`, headings and arrows `#0f5b6b`.
Escape `<` and `&` in labels (`&lt;`, `&amp;`), or the figure won't load.

## Tone

- Write as a colleague explaining something over coffee: "we", "you", "our lab".
- Explain first, then list. A table without a paragraph in front of it reads
  like a spec sheet.
- One idea per paragraph. Short sentences are fine; so is the odd joke.
- Be honest about uncertainty: "the evidence is mixed", "we don't know yet".
- Cite papers with a link when a claim matters ([Author et al. year](link)),
  and add them to `course/references.md`.
- Check facts that change quickly (prices, model names, policies) against
  the company's own page, and mark them with the AI-researched box and a
  date. If you can't confirm one, say so, or leave the specific out.
- No real data, secrets or internal hostnames in examples.

---

## After editing

Run `course/update_dashboard.bat` (or `python course/build_dashboard.py`) and
reload the dashboard.

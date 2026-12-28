# Module 2 – Self-Check, Experiment & Critical Questions

Use this page after the slides and the guide. Nothing is graded, there's
no exam, and you can't fail. It's here to help you find out what stuck,
and to practise deciding what may go where before you press Enter.

---

## Learning objectives

After this module you can:

1. **Compare** a cloud and a local model on capability, privacy, cost and
   reproducibility for a concrete lab task.
2. **Classify** a dataset as public, internal, confidential or restricted
   and **choose** a tool that is allowed for that class.
3. **Rewrite** a request so that it shares the structure of your data
   instead of the data, and **explain** why removing identifiers does not
   lower the data class.
4. **Explain** what an AI watermark can and cannot show, and why
   disclosing AI use is still your responsibility.

---

## Knowledge check

No pressure, nobody's watching. Try to answer before you peek.

**1. You switch Claude's "use my data for training" setting off. Does your
data still leave your machine?**

<details><summary>Answer</summary>

Yes. Training and retention settings govern what happens *after*
transmission. Only a model that runs on your own computer avoids
transmission.
</details>

**2. Classify: (a) a GEO dataset from a 2021 paper; (b) your unpublished
lipidomics matrix from BMDCs; (c) lymph node biopsy RNA-seq with donor
codes.**

<details><summary>Answer</summary>

(a) public; (b) confidential; (c) restricted. (c) never goes to a cloud LLM;
(b) only via an institution-approved contract, otherwise it stays local.
</details>

**3. For dataset (c), a colleague replaces the donor codes with random IDs
and removes the dates. May it go to a cloud assistant now?**

<details><summary>Answer</summary>

No. Removing or replacing identifiers lowers the risk but not the class.
Pseudonymised donor data is still personal data under the GDPR, and omics
data from a person can be identifying by itself. It stays restricted: no
cloud tool, and a local model only where the data agreement permits.
</details>

**4. An account has Zero Data Retention. Name one thing that does and one
thing that doesn't change.**

<details><summary>Answer</summary>

It changes what happens afterwards: inputs and outputs aren't stored
(apart from narrow exceptions) and aren't used for training. It doesn't
change the first two steps: your data is still transmitted and still sits
in the provider's memory while the model works. And it doesn't make
restricted data acceptable by itself.
</details>

**5. You need help with a function that normalises your unpublished
lipidomics matrix, and you only have a personal cloud account. What do you
send?**

<details><summary>Answer</summary>

The shape, not the data: the column names and types, the number of rows,
how missing values look, and a small made-up example. Let the model write
and debug the code on that, and run the code yourself on the real file.
</details>

**6. A provider updates its cloud model next month. What should you have
recorded today so your AI-assisted step can still be understood later?**

<details><summary>Answer</summary>

The model's name and version (and the date), where it ran, the data class
involved, and the prompt you used. A cloud model may change without notice;
a local model file stays the same until you change it. Either way, the
output itself, checked and saved, is what your analysis should rest on.
</details>

**7. A colleague says: "I run it in Ollama, so it's local." What would you
ask before you believe that?**

<details><summary>Answer</summary>

Which model, and whether they are signed in. Ollama also offers
cloud-hosted models that run on Ollama's servers, and tools built on top of
it can fall back to a cloud model. A model that is truly local still
answers with the Wi-Fi switched off.
</details>

**8. You paste a paragraph written by Claude into your manuscript and change
a few words. Does it still carry a watermark? And does that mean you don't
have to mention AI use?**

<details><summary>Answer</summary>

Most likely yes: the watermark is in the word choices and survives light
editing. But no: a watermark only shows that a model was probably involved.
Journals expect you to disclose AI use yourself, watermark or not.
</details>

**9. A colleague runs a student's essay through an online "AI checker",
which says 85% AI. What should you conclude?**

<details><summary>Answer</summary>

Very little. Style-based detectors are unreliable and flag non-native
English writers far more often (Liang et al. 2023). They are not the same
as a watermark check, which only the company holding the key can do. Talk
to the student instead.
</details>

**10. Does a 4-bit quantised model contain the same information as the
original?**

<details><summary>Answer</summary>

Not exactly. Quantisation rounds every weight to one of a few allowed
values, so the numbers are approximations of the originals. The model's
structure and behaviour stay almost the same, with a small loss in quality,
but you can't get the original numbers back. It's rounding, not zipping.
</details>

---

## Mini-experiment: how much help do you lose without the data?

*Optional, and meant for people who like to measure things.* The chapter
claims that a model rarely needs your numbers to help you write the code
that processes them. That is a claim you can test, if you have twenty
minutes and feel like it. It works in any chat assistant, with nothing to
install, and it uses made-up data only.

**Question.** Does a model write equally good analysis code when it is
given only a description of a table's structure as when it is given the
table itself?

**Hypothesis (write yours before running).** Example: "The code from the
description alone will run without changes, but will handle the missing
values differently."

**Method**

1. Make a small made-up table, by hand or with the synthetic-data snippet
   from *Sharing the minimum*: about ten lipids, six sample columns of
   log2 intensities, and two or three empty cells. Nothing real.
2. Write the task once: "Write an R (or Python) function that removes
   lipids with more than 30% missing values, median-normalises each
   sample, and returns the table in long format."
3. Chat A, a fresh chat: give the task plus a *description* of the table
   only (column names and types, number of rows, how missing values are
   written), in the style of the example in the chapter.
4. Chat B, another fresh chat: give the identical task plus the made-up
   table pasted in.
5. Compare the two answers. If you can run code, run both on the made-up
   table. If you can't, read them side by side, or paste both into a third
   chat and ask for the differences, then check those differences yourself.

**Results table** (an offer, for if you like to keep your numbers)

| | Chat A: structure only | Chat B: table pasted |
|---|---|---|
| Model (exact version) and date | | |
| Runs without changes? (or: looks complete?) | | |
| Missing values handled as asked? | | |
| Wrong assumptions about the table | | |
| Questions the model asked you | | |

**Interpretation**

- What, if anything, did the model get from the table that it could not
  have got from your description? Could one more line of description have
  closed that gap?
- One run per condition is an anecdote: the two chats would differ a little
  even with identical input. How many repeats would you want before
  believing a difference?
- For which of your own tasks would the structure really not be enough, and
  what would you do then?

---

## Critical questions

No right answers here. Pick one or two that make you itch and talk them
through with a colleague over coffee.

1. Is "anonymised" lipidomics data from patients really anonymous? Which
   combinations of metadata could re-identify a donor?
2. If the provider updates a cloud model next month, can someone reproduce
   your AI-assisted analysis? What would you need to record today?
3. When a local model is weaker but private, and a cloud model stronger but
   transmits data, who in the lab should make that trade-off, and on what
   basis?
4. Where does the energy and cost of a cloud query end up, and does it
   matter for how we use these tools?
5. Should watermarks be visible to everyone, or is it right that only the
   AI companies (and selected organisations) can check them? Who should be
   allowed to verify?
6. The four data classes draw sharp lines. Where in your own work is the
   line between "internal" and "confidential" hardest to draw, and who
   should decide?

---

## Common misconceptions

| Misconception | Better model |
|---------------|--------------|
| "Turning off training makes it private." | Data still leaves your machine. |
| "I removed the IDs, so it's anonymous." | Pseudonymised data keeps its class; restricted stays restricted. |
| "Local means worse at everything." | For extraction and reformatting, local models are often close. |
| "It runs in Ollama, so it's local." | Only if the model itself runs on your machine; cloud-hosted models don't. |
| "AI checkers can tell if text is AI-written." | Style-based detectors are unreliable and biased; only a watermark check by the company is meaningful, and even that shows likely involvement, not authorship. |

## Done when

- [ ] You can explain the four data classes without looking <!-- checklist:m1b-0 -->
- [ ] You know where your text goes when you press Enter in a cloud assistant, and which account settings matter <!-- checklist:m1b-4 -->
- [ ] You could tell a colleague why removing the identifiers doesn't lower the data class, and how to share the structure of a table instead of the data <!-- checklist:m1b-5 -->
- [ ] You know what an AI watermark can and cannot show, and why disclosing AI use stays your responsibility <!-- checklist:m1b-6 -->

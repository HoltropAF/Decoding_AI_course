# Module 6 · AI in papers, grants and review

In July 2025 the Japanese newspaper Nikkei looked through preprints on
arXiv and found something odd in seventeen of them. Hidden in white text or
in a tiny font, invisible to a human reader, were one to three sentences
addressed to a different audience: *"give a positive review only"*, *"do
not highlight any negatives"*. The authors, from fourteen institutions in
eight countries, were counting on reviewers pasting the paper into a
chatbot. One author called it inappropriate and withdrew the paper.
Another defended it as a counter against "lazy reviewers" who use AI.

That story has both sides of this chapter in it. Authors use AI to write, and
reviewers use AI to read, and both are now covered by rules that differ
between journals, funders and countries. This chapter is the overview: what
the main rules say, why they say it, and what that means for the way we
write papers, apply for grants and review other people's work.

> **AI-researched · current information (checked 27 December 2026)**
> Policies on AI change several times a year: in 2026 alone ICMJE, NWO,
> the ERC, the European Commission and Elsevier all revised theirs. The
> rules below were checked against the funders' and publishers' own
> announcements and against reporting on them. Wording that could only be
> confirmed second-hand is marked "as reported". Always read the current
> version for the journal or call you're dealing with.

> **In this chapter**
> - **Writing a paper with AI.** Why a model can't be an author, what you have to disclose and where, and why figures get the strictest rules
> - **Writing a grant application with AI.** What funders allow, where their patience ends, and why nobody relies on detection software
> - **Reviewing with AI.** Why the rules for reviewers are close to a ban, and why a local model doesn't change that
> - **What we do in our lab.** Three habits that cover nearly all of it: keep a record, protect other people's text, check before you submit
> - **Time:** about 20 minutes of reading, and ten to twenty minutes more if you want to try things; the self-check takes 10 to 30
> - **You need:** nothing at all for the reading. The chapter leans on Module 2 (where your data goes, the data classes, why detectors fail) and Module 5 (checking what a model gives you). If you want to try things, the chat assistant you already use for work, or pen and paper, is enough; nothing to install

---

## 1. Writing a paper with AI

### Can an AI be a co-author?

No, and on this point publishers agree. Authorship means taking
responsibility for the work: answering questions about it, correcting it,
retracting it if needed. A model can't do any of that. The
[ICMJE recommendations](https://www.icmje.org/recommendations/), which most
biomedical journals follow, say so explicitly (since January 2026 in a
section of their own on AI), as do
[Springer Nature](https://www.nature.com/nature-portfolio/editorial-policies/ai)
(the publisher of the Nature journals) and
[Elsevier](https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals).
Nature had already published its ground rules in January 2023, barely two
months after ChatGPT appeared
([Nature editorial 2023](https://doi.org/10.1038/d41586-023-00191-1)). The
same reasoning means you shouldn't cite a chatbot as a source for a fact:
cite the paper or database the fact comes from, after you've checked it
exists.

### What do I have to disclose?

Here the rules differ in the details but share the idea: if AI did more
than polish your language, say what it did and where. Springer Nature asks
for a description in the Methods section, and doesn't require you to
declare AI-assisted copy-editing (improving readability, grammar and
style of text you wrote yourself). Elsevier, which revised its policy in
August 2026, asks for a declaration statement when you submit, naming the
tool and what it was used for; ordinary spelling and grammar checkers
don't count. ICMJE asks authors to disclose AI use at submission, and
distinguishes between writing help, which belongs in the acknowledgements,
and AI used for collecting or analysing data or making figures, which
belongs in the methods, described well enough for someone else to repeat
it.

That last point is the one that matters most for us. If a model helped
annotate spectra, classify cells or write the analysis code, it's part of
the method, just like the software version of your peak picker. Record the
model, the version, the date and the prompt, as Module 2 recommends
(*Which data may go where?*).

### What about figures?

This is where publishers are strictest. The Nature journals don't allow
generative AI to create or alter images in submitted manuscripts, with a
narrow exception when the AI is itself part of the research method, and
then with full documentation in the methods. Elsevier's August 2026
revision draws the line in a slightly different place, as reported: AI
may help with an explanatory diagram such as a flow chart, if the caption
says so, but may not create or change images that are research data, and
general image generators are not to be used for graphical abstracts.
Ordinary adjustments of brightness and contrast that don't hide
information remain fine, as they always were. The reason is research
integrity: a microscopy image or a blot is data, and an image that a model
has "improved" is no longer a measurement. Journals increasingly run
image-forensics software on submissions to catch exactly this.

<details class="think"><summary>Pause and think: you used an AI assistant to write the R code that produced your volcano plot. Is that an "AI-generated figure"?</summary>

No. The figure is generated by your code from your data, and you can check
every step. That's AI-assisted *analysis*, which belongs in the methods
(the code is part of the method; ideally it's in your repository). What
journals forbid is a model producing or changing the image itself, where
nobody can trace the pixels back to a measurement.

</details>

> **In short**
> - AI can't be an author, and shouldn't be cited as a source.
> - Disclose AI use beyond language polishing; AI used in analysis belongs
>   in the methods.
> - Generative AI may not create or alter images that are data.

---

## 2. Writing a grant application with AI

### What do funders allow?

Funders are, on the whole, relaxed about applicants using AI and strict
about the responsibility that comes with it. The Dutch research council
NWO welcomes the use of generative AI in preparing applications, "provided
they do so responsibly": the applicant is always responsible for the
content, AI can't be an author, confidential information shouldn't go into
AI tools, and AI used as a source must be listed in the references
([NWO policy](https://www.nwo.nl/en/nwo-policy-on-the-use-of-generative-artificial-intelligence-gai)).
In March 2026 NWO updated the policy: the transparency rule was simplified
to just that last point, and applicants may no longer put hidden prompts
in their text. The Nikkei story clearly made an impression.

The European Commission's
[living guidelines on generative AI in research](https://research-and-innovation.ec.europa.eu/document/download/2b6cf7e5-36ac-41cb-aab5-0d32050143dc_en?filename=ec_rtd_ai-guidelines.pdf),
now in their third version (May 2026), set out the same principles for everyone in the
European Research Area: researchers stay accountable for what they produce,
are transparent about substantial AI use, and check every source, fact and
summary an AI gives them.

The American NIH went further in July 2025
([NOT-OD-25-132](https://grants.nih.gov/grants/guide/notice-files/NOT-OD-25-132.html)).
Since the September 2025 deadlines, applications "substantially developed
by AI" are no longer considered the applicant's original ideas, and an
investigator may submit at most six applications per calendar year, a rule
triggered partly by applicants using AI to submit dozens of proposals in
one round. Most of us won't apply to the NIH,
but it shows where funders' patience ends: AI as a writing aid is fine, AI
as a proposal factory is not.

### Will they check?

Not with detection tools. NWO states plainly that such software isn't
reliable enough and doesn't use it. Module 2 (*Can you
tell what AI made?*) showed why: detectors make too many mistakes, and
they are biased against people who write in a second language, which in a
Dutch lab is nearly all of us.

<details class="think"><summary>Pause and think: a colleague offers to paste the whole draft of your consortium application, with the partners' unpublished preliminary data and everyone's CV, into a cloud chatbot to tighten the text. What do the funders' rules say about that?</summary>

Using AI to tighten the text is fine: NWO welcomes it, as long as you do
it responsibly. The problem is what goes in. The partners' unpublished
results are confidential and the CVs are personal information, and
confidential information shouldn't go into AI tools. So polish your own
paragraphs, without the preliminary data and the CVs, and remember that
whatever comes back is yours to answer for: the applicant is always
responsible for the content.

</details>

> **In short**
> - Funders generally allow AI in writing applications; you remain fully
>   responsible for the content.
> - Keep confidential and personal information out of AI tools, and never
>   hide prompts in your text.
> - Detection tools aren't used as evidence; honesty is the policy.

---

## 3. Reviewing with AI

### Why are the rules so much stricter for reviewers?

Because the text isn't yours. A manuscript under review or a grant proposal
is confidential: unpublished results, new ideas, sometimes patient
information. Pasting it into a cloud chatbot hands it to a third party,
and Module 2 (*Where does my data go?*) showed that you can't always know
what happens to it there. So here the rules are close to a ban.

NWO prohibits referees and committee members from using generative AI in
assessing applications at all. The NIH has prohibited it for its reviewers
since 2023. The [European Research Council](https://erc.europa.eu/news-events/news/erc-clarifies-limits-ai-use-grant-evaluation)
clarified its rules on 24 March 2026: reviewers may not upload a proposal or
any part of it to an AI tool, and may not use AI to summarise a proposal,
judge its merit or draft the evaluation; they may use it to polish the
language of their own report or to look up general information, as long as
no proposal content goes in. Journal publishers say much the same. Elsevier
asks reviewers not to upload the manuscript *or their own review report*
into an AI tool, and Springer Nature asks reviewers not to upload
manuscripts and to declare any AI tool they used.

### Isn't a local model safe, then?

It solves the confidentiality problem, since nothing leaves your computer,
but not the other one. The ERC's first principle is that the evaluation
can't be delegated, and its ban on using AI to summarise or judge a
proposal applies whatever the tool: understanding the whole proposal is
the reviewer's job. That's the second reason behind all these
rules: an evaluation is a personal judgement you've been asked for because
of your expertise. Delegating it to a model, even partly, isn't what the
editor or the funder asked you to do.

<details class="think"><summary>Pause and think: you're reviewing a paper and want to check whether a statistical method the authors used is appropriate. Can you ask an AI?</summary>

You can ask a general question about the method ("when is a Wilcoxon test
inappropriate for paired data?") without pasting any of the manuscript,
just as you might look it up in a textbook. What you can't do is paste in
their methods section, or describe their unpublished results in enough
detail to identify them. And the judgement about whether *their* use was
appropriate stays yours.

</details>

> **In short**
> - Manuscripts and proposals under review are confidential; don't upload
>   them, or your review of them, to AI tools.
> - Many funders and journals forbid AI for summarising or judging, even
>   with a local model.
> - General questions without any of the content are usually fine.

---

## 4. What do we do in our lab?

The rules above look like a lot, but they come down to three habits that
fit what the rest of the course teaches.

The first is to keep a record as you go. It's far easier to write an
honest disclosure statement, or answer a reviewer's question, if you noted
at the time which tool you used for what. The course has a template for
exactly this, the [AI use log](../course/templates/ai_use_log.md): one line per
substantial use, with the tool, the task and how you checked the result.
It ends with a draft disclosure statement you can adapt to the journal.

The second is to treat other people's text as you treat patient data. A
manuscript you review, a colleague's draft grant, a confidential report:
none of these go into a cloud tool, however convenient. The data
classification in Module 2 (*Which data may go where?*) applies to them
just as it does to our own unpublished data.

The third is to check before you submit. Every reference real, every number
traced to its source, every figure made from data by code you can show.
That isn't a new rule for AI; it's what good science always asked. AI just
makes it easier to skip, and more embarrassing when someone notices. The
course's [AI output verification checklist](../course/templates/ai_output_verification_checklist.md)
goes through these points one by one, and Module 5 (*How do I keep it
honest?*) explains why they slip so easily.

> **In practice: the disclosure statement.** Situation: your paper is ready
> and the journal asks about AI use. What to do: go through your AI use log
> and sort the entries into language help (often doesn't need declaring)
> and anything that touched data, analysis or figures (methods section).
> What to check: the journal's own current policy, which beats any summary,
> including this one.

<details class="think"><summary>Pause and think: your co-author says "we only used it to fix the English, so there's nothing to declare." Is that always right?</summary>

It depends on the journal, which is the point of this chapter. Springer
Nature doesn't require you to declare AI-assisted copy-editing of text you
wrote yourself. Elsevier asks for a declaration naming the tool and what it
was used for, and only ordinary spelling and grammar checkers don't count.
ICMJE asks authors to disclose AI use at submission and puts writing help
in the acknowledgements. So "nothing to declare" may be true for one
journal and not for the next, and with a log the honest answer costs a
minute either way. It's also worth asking whether "fixing the English" is
all that happened: once a model changed what a sentence claims, it did
more than polish.

</details>

> **In short**
> - Keep an AI use log as you work; disclosure then takes minutes.
> - Other people's confidential text never goes into a cloud tool.
> - Check every reference, number and figure before you submit.

---

## 5. Summary and what's next

### Chapter summary

We started with seventeen preprints that carried a hidden message for a
chatbot: "give a positive review only". Module 5 had a name for that
trick, indirect prompt injection, and here it showed both halves of the
subject at once. Authors write with AI, reviewers are tempted to read with
it, and journals and funders have had to say what is acceptable on each
side.

For authors the rules are fairly calm. A model can't be an author, because
authorship means answering for the work, and for the same reason a chatbot
isn't a source you cite. Beyond language polishing you say what the AI did
and where: writing help in a declaration or the acknowledgements, and
anything that touched data, analysis or figures in the methods, described
so that someone else could repeat it. Images are the strict part, because
a blot or a microscopy image is a measurement, and a picture a model made
or "improved" is not. Funders take a similar line. They mostly welcome AI
as a writing aid, hold the applicant fully responsible, want confidential
information kept out of AI tools, and don't rely on detection software,
which makes too many mistakes and is biased against second-language
writers.

For reviewers the rules are close to a ban, for two reasons that are worth
keeping apart. The first is confidentiality: the manuscript or proposal
isn't yours, and pasting it into a cloud tool hands it to a third party.
The second is that an evaluation is a personal judgement, asked of you
because of your expertise, and it can't be delegated. A local model solves
the first problem and not the second. What remains allowed is small:
polishing your own report where the rules permit it, and general questions
that contain nothing of the text under review.

For our lab all of this comes down to three habits: keep an AI use log as
you work, treat other people's text as you treat patient data, and check
every reference, number and figure before you submit. And because these
rules change several times a year, the last habit behind the other three
is to read the current policy of the journal or the call in front of you.

**Key points**

- AI can't be an author or a source; the people on the author list answer for every word.
- Disclose what AI did beyond polishing your language; AI in the analysis is part of the method.
- Generative AI may not create or alter images that are data.
- Funders allow AI as a writing aid, not as a proposal factory, and don't use detectors.
- Text under review is confidential, and the judgement is yours: no uploading, no delegating, not even locally.
- A log kept as you go, and the journal's own current policy, settle most questions.

### Looking ahead

The three habits of this chapter are easy to agree with and easy to
forget, and a log that depends on everyone remembering it won't be kept
for long. That is where Part 3 of the course begins. Module 7 is about
writing rules down once, in files that an AI tool loads at the start of
every session, so that "note each substantial use in the log" and "no
real data in a cloud tool" become part of how the lab works and not
something each of us has to recall on a busy afternoon. Prefer a quick recap first? There are [slides for this module](slides.md).

### Further reading

- ICMJE: [Recommendations for the conduct, reporting, editing and publication of scholarly work](https://www.icmje.org/recommendations/) (updated January 2026), section V on artificial intelligence.
- Springer Nature / Nature Portfolio: [Artificial intelligence (AI) editorial policy](https://www.nature.com/nature-portfolio/editorial-policies/ai).
- Elsevier: [Generative AI policies for journals](https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals) (revised August 2026).
- NWO: [Policy on the use of generative artificial intelligence](https://www.nwo.nl/en/nwo-policy-on-the-use-of-generative-artificial-intelligence-gai) (updated March 2026).
- European Research Council: [ERC clarifies limits on AI use in grant evaluation](https://erc.europa.eu/news-events/news/erc-clarifies-limits-ai-use-grant-evaluation) (March 2026).
- European Commission: [Living guidelines on the responsible use of generative AI in research](https://research-and-innovation.ec.europa.eu/document/download/2b6cf7e5-36ac-41cb-aab5-0d32050143dc_en?filename=ec_rtd_ai-guidelines.pdf) (third version, May 2026).
- NIH: [NOT-OD-25-132, Supporting fairness and originality in NIH research applications](https://grants.nih.gov/grants/guide/notice-files/NOT-OD-25-132.html) (July 2025) and [NOT-OD-23-149](https://grants.nih.gov/grants/guide/notice-files/NOT-OD-23-149.html) on AI in NIH peer review (June 2023).
- Nature (2023). [Tools such as ChatGPT threaten transparent science; here are our ground rules for their use](https://doi.org/10.1038/d41586-023-00191-1).

---

## Try it: sort the log, then write the disclosure

The chapter is complete without this part. If you feel like playing with
its ideas, here is a small game of ten to twenty minutes, with nothing to
install: an AI use log for a paper that doesn't exist, which you sort the
way you would before submitting. Everything in it is made up, the lab, the
paper and the entries, so it can safely go into a chat assistant, and you
can just as well do it on paper. Take the steps that interest you and skip
the rest.

Imagine the paper is ready: a lipidomics and single-cell study of
dendritic cells. This is what the made-up log says the team did.

| # | What the log says |
|---|-------------------|
| 1 | A chat assistant improved the grammar and readability of the Discussion, which we wrote ourselves. |
| 2 | An assistant wrote the R code that normalises the lipid data and draws the volcano plot. We tested the code and ran it ourselves. |
| 3 | A model gave a first annotation of the cell clusters. We checked a sample of them against marker genes and corrected two. |
| 4 | An image generator removed the uneven background from one microscopy image for Figure 2. |
| 5 | An image generator made the graphical abstract. |
| 6 | An assistant suggested three references for the Introduction. They were added without being opened. |
| 7 | An assistant drew the flow chart of the workflow for Figure 1. |
| 8 | While the paper was in preparation, one of us reviewed a manuscript for a journal and pasted its methods section into a cloud assistant to ask whether the statistics were appropriate. |

1. Before you sort anything, write down a prediction: how many of the
   eight entries are simply not allowed, whatever you declare?
2. Sort each entry into one of four piles: *nothing to declare*, *declare
   as writing help*, *describe in the methods*, and *shouldn't have
   happened*. Where your answer depends on the journal, write down what it
   depends on.
3. For the entries in the last pile, note what the team should do now, and
   what they could have done at the time that would have been fine.
4. Write the disclosure in two or three sentences, from the entries that
   belong in it. The draft statement at the end of the
   [AI use log](../course/templates/ai_use_log.md) template shows the
   shape.
5. If you use a chat assistant, start a new chat, paste the table and ask:
   *"This is a made-up AI use log for a paper. Draft the AI disclosure
   statement for the manuscript, and tell me which entries are a problem
   and why."* Write down first what you expect it to miss. Then compare
   its answer with your piles: did it leave an entry out, soften one, or
   state a journal rule with more confidence than this chapter could?

<details class="think"><summary>Pause and think: how would you sort the eight? Have a go before you compare with ours.</summary>

Entry 1 is language polishing, and what follows depends on the journal:
Springer Nature doesn't ask you to declare copy-editing of your own text,
Elsevier's declaration only leaves out ordinary spelling and grammar
checkers, and ICMJE puts writing help in the acknowledgements. Entries 2
and 3 belong in the methods, with the model, the version, the date and the
prompt, and the volcano plot is not an "AI-generated figure", because code
you can read made it from your data. Entry 4 shouldn't have happened: the
image is data, so the team goes back to the raw image and makes the figure
again with ordinary, documented processing. Entry 5 is out as well, at the
Nature journals and, as reported, at Elsevier. Entry 7 depends on the
journal: as reported, Elsevier accepts AI help with an explanatory diagram
if the caption says so, and the Nature journals don't allow generative AI
images. Entry 6 isn't a disclosure question at all but a checking one:
open each reference, and cite it only if it exists and says what you cite
it for. And entry 8 has nothing to do with this paper's disclosure. It is
a breach of confidentiality in someone else's review, which no statement
repairs; a general question about the test, without any of the manuscript,
would have been fine.

That makes three that shouldn't have happened (4, 5 and 8), one that isn't
finished (6), and one or two that turn on the journal.

</details>

### On paper

Steps 1 to 4 need no assistant at all: sort the table with a pen, and
write the statement by hand. For step 5, swap your sorting with a
colleague's and look at where you differ. The entries you disagree about
are usually the ones where the journals disagree too.

If you tried it, you will have seen that sorting a log takes minutes when
the log exists, and that the hard cases aren't about what to declare but
about what should never have gone into the tool. One question to take to
the group: which of these eight would have been caught in our lab before
submission, and by whom?

---

**Previous:** [Module 5 – Making it reliable](../module_05_making_it_reliable/README.md) ·
**Next:** [Module 7 – Skills & Standards](../module_07_skills_and_standards/README.md)

# Which tool for which job?

"Should I use ChatGPT or Claude for this?" is one of the most common
questions about AI, and the honest answer is that the differences are
smaller than the marketing suggests and change every few months. Still,
each tool has a character: things it does particularly well, things to
watch out for, and, most important for us, different rules about what
happens to your data.

This page is the reference behind Module 2's *Which tool should I use?*.
The chapter gives you the way to choose, which starts from your data and
not from the tool; this page describes the tools themselves, one by one, so
you can look one up when you need it. It is also the page in the course
that ages fastest, which is why it lives here, where it can be updated in
one place.

> **AI-researched · current information (checked 8 October 2026; the notes on Claude's watermark, Copilot and the EU Data Boundary, and Mistral's assistant re-checked 27 December 2026)**
> This page describes a fast-moving situation. It was researched and
> written with the help of an AI assistant (Claude), using web searches.
> Facts come from the companies' and regulators' own documentation plus
> independent news coverage or scientific papers; judgements about
> strengths come from several comparison sites, which don't always agree.
> Things may have changed since: the sources are on the
> [References](references.md) page.

> **It's okay:** you don't need to know all of these. Read about the one or
> two your institution offers, skim the table, and come back when a
> colleague mentions a tool you haven't tried.

---

## 1. Why do the tools differ?

### Where do the differences come from?

Under the hood, all of these are large language models built on the same
recipe (Module 1, part 2), so where do the differences come from? Partly
from who makes them: ChatGPT and the GPT models come from OpenAI, Claude
from Anthropic, Gemini from Google, Llama from Meta, Mistral from the French
company Mistral AI, and Qwen from Alibaba. Partly from whether they are
open. ChatGPT, Claude and Gemini are *closed*: only available through the
company's apps and servers. Llama, Mistral, Qwen and Gemma (Google's open
sibling of Gemini) are *open-weight*: the trained model can be downloaded
and run on your own computer, which is what programs like Ollama do.

Each company also trains its models differently, with different data,
different sizes and different post-training (Module 1, *How did it learn?*). OpenAI popularised
training on human ratings
([Ouyang et al. 2022](https://arxiv.org/abs/2203.02155)), while Anthropic
also trains with a written set of principles
([Bai et al. 2022](https://arxiv.org/abs/2212.08073)). That is why they have
different "personalities", different strengths (one may be better at code,
another at long documents) and different blind spots. Much of what feels
like a difference between "ChatGPT" and "Claude", though, is really a
difference between their apps: search, file upload, memory, coding agents,
image generation. And what happens to your data after you send it differs
per company and per account type, which is why the data rules
(Module 2, *Which data may go where?*) come first. There is no single "best" one; they leapfrog each other every few months.
For our work, the more useful questions are where your data goes, and how
well a tool does on *your* task. The table gives a quick overview of the
eight tools you're most likely to meet; below it, a closer look at each.

| Tool | Made by | Particularly good at | Watch out for |
|------|---------|----------------------|---------------|
| **ChatGPT** | OpenAI | All-rounder with the most features: voice, images, web research, file analysis | Consumer accounts are not for confidential data |
| **Claude** | Anthropic | Careful writing, long documents, code; Claude Code for working inside a project | Same; confident tone when wrong, like the others |
| **Microsoft Copilot** | Microsoft | Built into Word, Excel, Outlook and Teams; can use your organisation's files | Only as good as the files it can reach; check which version your account has |
| **Gemini** | Google | Very long documents, video and audio, Google Workspace | Consumer accounts are not for confidential data |
| **Ollama** (+ open models) | Open-source project; models from Meta, Alibaba, Google, Mistral, OpenAI and others | Complete privacy when the model really runs on your own computer, offline | Smaller models: weaker at complex reasoning, slower; its "cloud" models are not local |
| **GitHub Copilot** (coding) | GitHub / Microsoft | Code suggestions as you type, in your editor; choice of models | Suggests plausible code, not necessarily correct code |
| **Image generators** | OpenAI, Google, Midjourney, Adobe and others | Illustrations, icons, concept art for slides and posters | Not allowed in figures for many journals |
| **NotebookLM** (research) | Google | Answering questions only from documents *you* upload, with citations | Only as complete as the sources you give it |

<!-- speak: The table gives an overview of eight tools. ChatGPT, from OpenAI, is the all-rounder with the most features. Claude, from Anthropic, is strong at careful writing, long documents and code. Microsoft Copilot is built into Word, Excel, Outlook and Teams and can use your organisation's files. Gemini, from Google, handles very long documents, video and audio. Ollama runs open models on your own computer, completely privately as long as you use local models and not its cloud ones, but they are smaller and weaker. GitHub Copilot suggests code in your editor. Image generators make illustrations for slides and posters, but are not allowed in figures for many journals. And NotebookLM answers questions only from documents you upload, with citations. -->

### ChatGPT (OpenAI)

ChatGPT is the tool most people tried first, and it is still the one with
the broadest set of features in a single place: you can talk to it, ask it
to search the web and write a report, upload a spreadsheet and have it
analyse it with code, generate an image, or set up small automated tasks.
That breadth makes it a good default for everyday questions and for
exploring what AI can do at all. OpenAI's most capable models are, in the
comparisons we checked, consistently among the strongest for difficult
reasoning and coding. In our lab it's great for public material,
brainstorming and general coding help, but a free or personal account is
not the place for unpublished data. OpenAI also offers business and
enterprise plans with stricter terms; whether those are available to us is
a question for the institution.

### Claude (Anthropic)

Claude has a reputation for clear, careful writing and for working well
with long documents, such as a full manuscript or a long protocol. It is
also one of the strongest models for programming, and Anthropic's Claude
Code (Modules 5–7) turns it into an agent that can work inside a project
folder: read files, run tests and propose changes, with your approval.
Several comparison sites rate Claude's top models highest for complex
coding and long, multi-step work. That makes it a strong choice for our
writing and code, with the same data rules as for ChatGPT. Text from
current Claude models carries an invisible watermark, introduced from
August 2026 (*Can you tell what AI made?*). In the
spirit of honesty: this course was largely written with Claude, so we're
not entirely neutral here. Try the others too.

### Microsoft Copilot

Copilot is Microsoft's assistant, built into the programs we already use:
it can summarise a long Teams meeting, draft an email in Outlook, rewrite a
section in Word, or explain a formula in Excel. Its biggest advantage is
that, with a work account, it can draw on the files and emails you already
have access to in the organisation, and it respects the same permissions.

For our lab this may well be the most important one. When you're signed in
with an organisational account, Microsoft says your prompts and responses
are covered by the same contractual terms as your email in Exchange and
your files in SharePoint, are not used to train its models, and fall under
its EU Data Boundary commitments. That can make it the safest *cloud*
option for work data, *if* our institution has set it up that way, so ask
IT or the data steward whether your account has this "enterprise data
protection" before assuming it. Two details are worth knowing. When Copilot
searches the web, the search queries go to Bing under separate terms. And
Copilot can also use Anthropic's Claude models, which until late 2026 were
processed outside the EU Data Boundary; in November 2026 Microsoft
announced that this processing would move inside the boundary for EU and
EFTA customers, with Claude switched on by default for eligible tenants
from 9 December 2026. When we checked on 27 December 2026, parts of
Microsoft's own documentation still described the old situation, so ask IT
what applies to our tenant. (In 2026 Microsoft also started calling
"Microsoft 365 Copilot" simply "Microsoft Copilot"; documents may use
either name.)

### Gemini (Google)

Gemini's strengths are handling very large amounts of material at once and
working with more than text: long PDFs, recorded lectures, audio and video.
It is woven into Google's products (Gmail, Docs, Drive, Android) and, like
the others, offers web research and image generation. Google has also
watermarked Gemini's output with SynthID since 2024. It's handy for long
documents and multimedia, and if you already work in Google's tools; the
same data rules apply as for the other consumer apps.

### A European option

Mistral, a French company, offers its own assistant, Vibe (called Le Chat
until May 2026), and open models, and says it hosts data in the EU by
default. For a
European lab that can matter, although "EU-hosted" is not the same as
"approved for confidential data": the same institutional check applies.

---

## 2. Which specialists are worth knowing?

### Coding, images and research

Next to the general assistants, three kinds of specialist tools are worth
knowing about. For **coding**, GitHub Copilot lives inside your code editor (VS Code,
JetBrains, Visual Studio and others). It suggests code as you type, explains
code, writes tests and, increasingly, carries out larger changes as an
agent, and you can choose the model behind it, from OpenAI, Anthropic,
Google and others. Similar tools include Claude Code (Modules 5–7),
OpenAI's Codex and the Cursor editor. For R and Python they're a big
time-saver, especially for the boring parts like plots, parsing and tests.
Treat their suggestions like code from a fast but inexperienced colleague:
plausible, often right, sometimes subtly wrong. Check that no data ends up
in your prompts, and check what your institution's licence allows.

For **images**, several tools turn a text description into a picture:
OpenAI's image model inside ChatGPT, Google's Gemini image model, Midjourney
(known for artistic quality), Flux (open-weight) and Adobe Firefly. Adobe
says it trains Firefly only on content it has rights to, such as Adobe
Stock and public-domain material, which matters if you worry about
copyright, and text inside images, once a weak spot, has improved a lot.
These are fine for slides, posters, course material and illustrations of
ideas, but not for figures in papers: *Nature*, for example, does not
accept images made with generative AI in its publications, because their
origin can't be verified. For scientific schematics, purpose-built tools
like BioRender, or drawing it yourself, remain the safe route. And never let
an image generator "improve" a microscopy image or a blot: that's image
manipulation.

For **research**, NotebookLM from Google works differently from a chatbot.
You upload your own sources (papers, protocols, notes) and it answers
questions *only* from those, with numbered citations pointing to the exact
passage. That makes it far less prone to inventing things than a general
assistant, and very useful for getting to grips with a stack of papers; it
can also turn your sources into study guides or a spoken summary. Related
tools include Perplexity (web search with sources) and Elicit (searching and
summarising scientific literature). They're excellent for published papers,
but remember that uploading means sending the documents to Google, so the
usual data rules apply to unpublished work.

---

## 3. So which one do I pick?

Start from the data, as Module 2 does: classify it first, and only then
look at the task. The decision tree in Module 2 (*Which tool should I
use?*) puts the two questions in order, and the habit that carries
furthest is the one described there: describe the *shape* of confidential
data to a strong model, let it write the code on a made-up example, and
run that code yourself.

> **In short**
> - The tools share one recipe; they differ in training, in the app around the model, and in what happens to your data.
> - There is no single best one, and the ranking changes every few months. Test on your own task.
> - The account type matters more than the brand: a consumer account is never the place for confidential data.
> - Choose by data first and task second; Module 2 has the decision tree.

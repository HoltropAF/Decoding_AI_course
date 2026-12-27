# Module 2 · Using AI safely

It's Thursday, late in the afternoon, and the figure has to be in
tomorrow's lab meeting. Your normalisation script stops with an error you
don't understand, so you copy the error into a chat window, and, to be
helpful, the first forty rows of the table it choked on. Half a minute
later the script runs. It is only on the bike home that the thought
arrives: that was the unpublished lipidomics matrix, sample codes and all.
Where is it now? Who can read it? And can you get it back?

Module 1 ended with exactly this colleague, the third of the lunchtime
stories, still quietly wondering whether pasting that table was okay. This
chapter answers the question, and it turns out to be less about AI than
about something we already know how to do: thinking about who will see a
thing before we send it. We follow the data from your keyboard to the
provider's servers, sort our own data into four classes that tell you what
may go where, and only then look at the tools themselves and at what they
are good for on an ordinary working day.

Then we turn around and look at what comes *out*. Much AI-written text now
carries an invisible mark, there are websites that claim to detect AI
writing, and around all of it run the big debates you hear at conferences
and at the coffee machine. You don't need to have read Module 1 the same
week, but this chapter leans on its main idea: a language model writes
plausible text one token at a time, and that is why its output always
needs checking.

> **In this chapter**
> - **How do I use it safely?** Where your data goes, which data may go where, which tool to choose, and everyday use
> - **The bigger picture:** watermarks and AI detectors, and the big debates around AI
> - **Time:** about 60 minutes of reading, plus about 30 minutes for the exercise and self-check
> - **You need:** nothing installed. For the exercise, pen and paper and a look at the settings of an AI account you already have

---

## 1. How do I use it safely?

### Where does my data go?

So where did that table go? To answer that, we have to follow the data. A
model
is a big file plus software to run it, and before we look at any particular
tool, there's one question that matters more than all the others: where does the model run? There are roughly two
possibilities, a company's servers or your own computer, and for our data
that choice has more consequences than any other in this course.

![Cloud: your prompt crosses to the provider's servers. Local: prompt and model stay on your laptop](../figures/cloud_vs_local.svg)

*Cloud vs local: what crosses the boundary of your computer.*

Whichever cloud tool you use, the same thing happens to your data. When you
paste a paragraph into a chat app, it travels over an encrypted connection
to a data centre, is processed on hardware you'll never see, and the answer
travels back. Whether a copy is kept for a few weeks, for as long as your
chat history exists, or not at all depends on your account type and
settings, and so does whether it may be used to improve future models. In
other words, account settings and contracts decide *retention* and
*training use*, not whether the data leaves your machine. None of that is
sinister; it's how cloud software works. But it does mean the question "am
I allowed to send this?" has to be asked *before* you press Enter, because
afterwards it's out of your hands. That isn't a hypothetical. In
the spring of 2023, a few months after ChatGPT appeared, engineers at
Samsung pasted confidential source code into it
([CSO Online, 2023](https://www.csoonline.com/article/3695170/samsung-bans-staff-ai-use-over-data-leak-concerns.html)), for example to check it
for errors. Once the text was on the provider's servers, Samsung couldn't
take it back, and the company temporarily banned generative AI tools on
company devices in a large part of its business. Many companies and universities wrote their first AI policies
around that time; our data rules are part of the same story.

It helps to see the whole journey, because people often mix up the steps.
First your prompt, any attached files and, for an agent, every file it
decides to read, travel to the provider over an encrypted connection. Then
the model runs on the provider's hardware, with your data in their memory
for as long as the request takes. Those two steps always happen with a
cloud model; no setting changes that. Only after that do settings and
contracts come in: whether inputs and outputs are logged (for abuse
monitoring, chat history or debugging) and for how long, from days to
years; whether your conversations may be used to train future models; and
whether flagged content can be read by the provider's safety staff. Agents
deserve a special mention. A coding agent working in a project folder can
read any file it has permission to open, including data folders, `.env`
files with passwords and old exports, and whatever it reads is sent along
as part of the conversation. That's why Modules 6 and 7 spend so much time
on keeping agents to the folders they need.

#### Accounts and contracts

You'll sometimes hear that an account is safe because it has **Zero Data
Retention** (ZDR). That is a contractual arrangement in which the provider
processes your request but doesn't store the inputs or outputs afterwards,
apart from narrow exceptions such as legal requirements, and doesn't train
on them. It's a real improvement, but notice what it doesn't do: your data
still leaves your machine and sits in the provider's memory while the model
works. ZDR is usually only available with API or enterprise agreements, not
with free or personal chat accounts. It may not cover every feature, such
as file storage, chat history or some integrations. And it doesn't make
restricted data, such as patient data or data under a data use agreement,
acceptable unless the agreement and your data protection officer explicitly
say so. The table shows the typical pattern across account types. Provider
terms change, so check the current policy, and note the date you checked,
before relying on any row.

| Account type | Training on your data | Retention | Suitable for |
|--------------|----------------------|-----------|--------------|
| Free / personal consumer | Often opt-out, sometimes on by default | Chat history until deleted, plus the provider's retention period | Public data only |
| Paid personal (Pro, Plus) | Opt-out available | As above | Public, and internal with training switched off |
| Team / Enterprise | Off by default under business terms | Configurable, with admin controls | Internal; confidential if approved by the institution |
| API with ZDR | Off | None beyond the request | Confidential, if approved by the institution |
| Local model (on your own computer) | Not applicable | Only what you save yourself | All classes, within any data use agreement |

<!-- speak: The table compares account types. Free or personal consumer accounts often train on your data unless you opt out, keep your chat history, and are suitable for public data only. Paid personal accounts let you opt out of training and suit public and internal material. Team and enterprise accounts don't train on your data by default and have admin controls; they suit internal data, and confidential data if the institution approves. An API with zero data retention keeps nothing beyond the request and can be used for confidential data if approved. A local model on your own computer keeps only what you save yourself and suits all classes, within any data use agreement. -->

Whatever account you use, check its settings once, and note the date you
checked. The menus differ per provider and change over time (in Claude
it's *Settings → Privacy*), but these are the things to look for:

- [ ] Training on your data is off, or you've confirmed it's off by default for your account type
- [ ] You know how long your conversations are kept, with training on and off
- [ ] Conversations with anything you wouldn't want stored are deleted
- [ ] You know your account type: personal, Team or Enterprise, or API
- [ ] Connected services you don't need (Google Drive, GitHub, email) are removed
- [ ] You know who can see your projects and conversations in a shared workspace

#### How big is "big"?

Whether a model can run on your own computer comes down to its size, so it
helps to know what a model physically is. The **model** is a very large file of numbers that turns input into
output. When people say "GPT-4o", "Claude
Sonnet" or "Llama 3.1 8B", they are naming a model. Its size is counted in
**parameters** (also called weights): the numbers tuned during training. "8B" means 8 billion parameters. Each
parameter is a number, usually stored in 16 bits (2 bytes) when a model is
shared, so an 8-billion-parameter model is about 16 GB. More parameters
usually means more capable, and also more memory and computing power
needed.

To make models smaller, there's **quantisation**: storing each number with less
precision, typically about 4 to 5 bits instead of 16. It's worth being clear about what
that means, because "compression" can suggest something like a zip file,
which gives you back exactly the same file. Quantisation doesn't: it
*rounds*. A 16-bit number can take about 65,000 different values; a 4-bit
number only 16. So every weight is replaced by the nearest of a small set of
allowed values (worked out per block of weights, so the rounding fits each
part of the model well). The model keeps the same structure and does the
same calculations, just with slightly less precise numbers, a bit like
reporting concentrations to two significant figures instead of six. The
cost is a small loss in quality, usually hard to notice for everyday tasks;
the gain is a model about a third of the size. That brings our 8B model down
to roughly 5 GB, which is the size of the file you get when you download a
model such as `llama3.1:8b` to run it yourself. The
largest cloud models are many times bigger and run on clusters of
specialised chips, which is a big part of why they are more capable, and why
they can't run on your laptop.

#### Local models: Ollama and LM Studio

[Ollama](https://ollama.com) is not a model but a program that runs
open-weight models on your own computer: Llama (Meta), Qwen (Alibaba),
Gemma (Google), Mistral, DeepSeek, and OpenAI's own open models (gpt-oss).
The model then answers from your own machine, in a chat window or to your
own scripts, without anything being sent away. LM Studio does the same with
a friendlier window. Nobody is expected to install either for this course;
what matters here is the idea, because it is the other end of the scale
from the cloud tools.

| | Cloud flagship | Local model |
|---|---|---|
| Data leaves machine | Yes | **No** |
| Reasoning on complex, multi-step tasks | Strongest | Noticeably weaker |
| Simple extraction / summarising / reformatting | Excellent | Often close to cloud |
| Cost | Per token | Hardware + electricity |
| Speed | Fast, scalable | Depends on GPU/RAM |
| Reproducibility | Provider may update model | You pin the exact weights |
| Setup | API key | Install + model download (GBs) |

<!-- speak: The table compares a cloud flagship model with a local model on your own computer. With the cloud model your data leaves your machine; with the local one it doesn't. The cloud model is strongest at complex reasoning, while the local one is noticeably weaker, though often close for simple extraction, summarising and reformatting. The cloud costs money per token; local costs hardware and electricity. Cloud is fast; local depends on your computer. A cloud provider may update its model at any time, while locally you pin the exact version. -->

Running a model locally is a bit like having a smaller, slower, but entirely
private colleague in the room. On a typical lab laptop without a dedicated
graphics card, an 8-billion-parameter model writes a few words per second:
perfectly fine for reformatting a table, summarising a protocol or drafting
a function, frustrating for long documents. How big a model your computer
can handle depends mostly on its memory. As a rule of thumb, a quantised
7–8B model needs about 6–8 GB of RAM or graphics-card memory (VRAM), a 14B model about
10–12 GB, and models of 32B and up need a workstation graphics card or an
Apple Silicon laptop with at least 32 GB of memory. The model also never
changes unless you change it, which is a real advantage for
reproducibility: the `llama3.1:8b` you used for an analysis today is
exactly the same file next year, while a cloud model may have been updated
several times in between. That makes a local model the safe place for
anything confidential, if you have one set up: ideal for reformatting,
extracting, summarising and drafting code, and less suited to hard
reasoning over long documents. If you don't have one, the answer for
confidential data is not a consumer chat window but one of the routes later
in this chapter: an institution-approved tool, or sending the structure of
your data instead of the data.

Three caveats decide whether "local" really is local. Ollama listens only
on your own computer by default (`127.0.0.1`); changing that setting to
`0.0.0.0` exposes the model, and whatever you send it, to the whole
network. Chat windows or editor plugins that sit on top of Ollama may add
telemetry or quietly fall back to a cloud model, so check their settings.
And since late 2025 Ollama itself also offers cloud-hosted models: once you
are signed in to an Ollama account, models marked as "cloud" run on
Ollama's servers, not on your laptop. So the name "Ollama" alone no longer
guarantees that nothing leaves your machine. For confidential data, use
only models you downloaded yourself, stay signed out or switch the cloud
features off in the settings, and remember the simple test: a model that is
truly local still answers with the Wi-Fi off.

Curious to run a model on your own laptop? It's optional, and the how-to,
together with the choices that come with it (which version to download, why
a long document can be cut off without warning, which licence a model comes
with), is on the Extra reading page
[Local models, one step further](../course/local_models_further.md).

---

### Which data may go where?

So was our colleague's pasted table okay? That depends entirely on what
was in it. Now that we know cloud tools send data away, the next question
is which of our data may be sent at all. This is the section we'd most like everyone to
remember. Most of the risk
with AI tools isn't dramatic hacking; it's someone pasting a table they
shouldn't have, in a hurry, because it was convenient. A few simple habits
prevent nearly all of that.

#### Data classification for our lab

A quick way to decide is to sort data into four classes. If you're unsure
where something falls, ask a colleague: that's exactly the kind of
conversation this course is meant to start.

| Class | Examples | Cloud LLM allowed? |
|-------|----------|--------------------|
| **Public** | Published papers, GEO/MetaboLights datasets, public pathway DBs, open-source code | Yes |
| **Internal** | Lab protocols, analysis code without embedded data, grant drafts | With approved account settings (no training use) |
| **Confidential** | Pre-publication DEG lists, lipidomics matrices, unpublished figures and manuscripts, reviewer comments | Only via institution-approved contract (e.g. ZDR); otherwise local only |
| **Restricted** | Patient/donor-derived data, anything with identifiers, data under a DUA or GDPR special category | **Never** to a cloud LLM; local only, and only where the DUA permits |

<!-- speak: The table sorts data into four classes. Public data, like published papers and public datasets, may go to cloud AI. Internal material, like lab protocols and analysis code without data, may go to cloud AI with approved account settings. Confidential data, like unpublished results, drafts and reviewer comments, only through an institution-approved contract, otherwise local only. Restricted data, like anything from patients or donors, never goes to cloud AI; local only, and only if the data agreement allows it. -->

Most of the time the class is obvious; the tricky cases are the in-between
ones. A methods section from a published paper is public; the same section
in your draft manuscript is confidential until it's out. A lipid feature
table from MetaboLights is public; the same kind of table from our own
unpublished study is confidential, and if it comes from patient material,
restricted. Notice that the *type* of data doesn't decide the class. Where
it comes from, and whether it has been published, does. And when in doubt,
treat data as one class higher.

#### Five habits to remember

If you only keep five things from this module, keep these. First, classify
before you paste: for real experimental data, the default answer is "local
or not at all" until you've checked. Second, send code and descriptions, not
data: column names, a five-row made-up example and the error message are
usually all a model needs to help. Third, remove identifiers from anything
you do share, such as sample IDs, donor codes, file paths with names in them
and free-text notes (*Sharing the minimum*, below,
shows how). Fourth, check the settings of every AI account you use: whether your
chats may be used for training, how long they're kept, and who can see your
chat history (*Where does my data go?* has a checklist). And
fifth, never put secrets in prompts: API keys, database passwords and access
tokens belong in environment variables, not in a chat.

None of these habits are about distrusting the AI companies. They are the
same habits we already have around email and shared drives: think about who
will see something before you send it, share the minimum, and keep keys out
of documents. The only new thing is that a chat window *feels* private, like
a notebook, while technically it is much closer to an email to a third
party.

#### Sharing the minimum

The second and third habits deserve a closer look, because they solve most
problems before they start. Most coding and debugging questions need the
*shape* of your data, not the data itself. Instead of pasting your
lipidomics matrix, describe it:

```text
I have a CSV with 312 rows (lipid species) and 24 columns:
- 'lipid' (string, e.g. "PC 34:1", "Cer 18:1;O2/16:0")
- 'class' (string, e.g. "PC", "Cer")
- 22 numeric columns named S01..S22 (log2 intensities, ~5% NaN)
Sample metadata is a separate CSV: sample_id, condition (ctrl/LPS), timepoint (0h/6h/24h).
Write a function that ...
```

Or let a few lines of code make a synthetic stand-in that looks like the
real thing, and share that instead:

```python
import numpy as np, pandas as pd
rng = np.random.default_rng(0)
lipids = [f"PC {c}:{d}" for c, d in zip(rng.integers(30, 40, 10), rng.integers(0, 6, 10))]
demo = pd.DataFrame(rng.normal(20, 2, (10, 6)), index=lipids,
                    columns=[f"S{i:02d}" for i in range(1, 7)])
demo.to_csv("synthetic_example.csv")
```

> **Tip:** sometimes the AI needs to know what is actually *in* your files:
> how the folders are organised, which columns hold text and which hold
> whole numbers or decimals, which symbols or odd characters turn up, how
> many values are missing. You don't have to upload the files for that. Ask
> the AI to write a small script that inspects them and writes a report, for
> example: "Write a Python script that walks through this folder, lists the
> files per subfolder, and for every CSV reports each column's type, the
> number of missing values, the range of the numbers and the special
> characters that occur." Read the script before you run it (it should only
> read files, never change or send them), run it on your own computer, check
> the report for names or IDs, and paste only the report back. The AI then
> knows enough to help, and the values in your files never left your
> machine.

Before you share anything that does contain real material, and that your
data class allows you to share at all, strip what could identify people or
projects: sample, donor, patient, animal and
biobank IDs; dates of birth and collection dates (shift or bin them if they
matter); free-text clinical or experimental notes; file paths with names or
project titles in them, like `C:\Users\jdoe\ProjectX_unpublished\`;
instrument serial numbers and internal server names; and collaborators'
names in unpublished work. Error messages are a sneaky source, because they
often contain paths, usernames and even data values
(`ValueError: could not convert 'P-0231_LN_d3'`). If a model has to reason
about results, for example to interpret pathways, send the aggregated
minimum: the top genes with their direction, or which lipid classes go up
or down, not the full matrix with every sample. And if a secret such as an
API key ever does end up in a chat, replace it straight away (developers
call this *rotating* the key); deleting the chat is not enough.

If you replace identifiers often, a small helper keeps it consistent. It
turns each ID into a stable code and blanks out file paths:

```python
import hashlib, re

def pseudonymise(value: str, salt: str) -> str:
    """Stable replacement for an identifier; hard to reverse while the salt stays secret."""
    return "ID_" + hashlib.sha256((salt + value).encode()).hexdigest()[:8]

def scrub_paths(text: str) -> str:
    """Replace absolute Windows/Unix paths with a placeholder."""
    text = re.sub(r"[A-Za-z]:\\[^\s'\"]+", "<PATH>", text)
    return re.sub(r"(?<![\w.])/(?:home|Users|data|mnt)/[^\s'\"]+", "<PATH>", text)
```

Keep the salt (the secret word mixed into the codes) on your own computer;
without it, short IDs can be worked out again by simply trying them all.
The path scrubber catches the common shapes, not all of them (it misses
network shares and paths with spaces in them, for example), so read the
result before you paste it.

One thing these helpers do not do is change the class of your data.
Removing or replacing identifiers lowers the risk; it doesn't make
restricted data shareable. Under the GDPR, pseudonymised patient or donor
data is still personal data
([Article 4(5) and Recital 26](https://eur-lex.europa.eu/eli/reg/2016/679/oj)),
and omics data from a person can identify that person by itself, without
any name attached. So patient- and donor-derived data stays restricted
however carefully the IDs were replaced: never to a cloud tool, and to a
local model only where the data agreement permits. Stripping identifiers is
for the classes below that, as an extra layer of care.

#### Unpublished results and manuscripts

Pre-publication data, such as DEG lists, lipid and metabolite change
tables, unpublished figures, manuscript drafts and reviewer reports, is the
lab's most valuable and most easily leaked asset, so it gets a few extra
rules. Real values stay on your own computer (with a local model, or with
code you run yourself), unless the institution has approved a specific
cloud contract for confidential research data. Never upload a
collaborator's unpublished manuscript without their consent, and never
upload a manuscript or grant proposal you are reviewing for a journal or
funder: most publishers and funders explicitly forbid it (what they allow
and forbid is on the Extra reading page
[AI in papers, grants and review](../course/ai_in_papers_and_grants.md)). When AI
contributes to a result, record it in the project log: the model and
version (for example `llama3.1:8b-instruct-q4_K_M`, or the cloud model's
name), where it ran, which data class was involved, and the prompt you
used. And verify everything quantitative: fold changes, statistics, gene,
LIPID MAPS or HMDB identifiers and references are checked against the
source or recomputed with code.

And if something does end up where it shouldn't, don't try to undo it
quietly. Stop, write down what was sent, to which tool and when, delete the
conversation, replace any password or key that was in it, and tell your
PI, and the data protection officer if personal data was involved.
Reported straight away, a slip like this is usually easy to contain.

It all comes down to a handful of questions to ask yourself before you
press Enter. What class is this data, and does my account allow that
class? Could I send the structure or a synthetic example instead of real
values? Have I removed identifiers, paths and secrets? Would I be
comfortable if this prompt showed up in a provider's log? And am I
recording what I did? If any answer is "no" or "not sure", don't send it:
share the structure instead, keep it local, or ask first.

<details class="think"><summary>Pause and think: a published paper's supplementary table, and the same kind of table from your own unpublished study. Same class?</summary>

No. The published one is public: anyone can download it, so pasting it
into any tool is fine. Your own unpublished table is confidential until it's
published, and restricted if it comes from patient or donor material. The
type of data is the same; its origin and publication status decide the
class.

</details>

> **It's okay:** if you're not sure which class something falls in. Ask a
> colleague or the data steward, and treat it as one class higher in the
> meantime. That conversation is exactly what this course is meant to start.

---

### Which tool should I use?

With the data rules in mind, we can finally pick a tool. Say you want help
with a lipidomics run of 200 samples, the running example of Module 1,
in which a few samples look unusual: which assistant do you
open, and what may you show it?

> **AI-researched · current information (checked 8 October 2026; the notes on Claude's watermark, Copilot and the EU Data Boundary, and Mistral's assistant re-checked 27 December 2026)**
> This section describes a fast-moving situation. It was researched and
> written with the help of an AI assistant (Claude), using web searches.
> Facts come from the companies' and regulators' own documentation plus
> independent news coverage or scientific papers; judgements about
> strengths come from several comparison sites, which don't always agree.
> Things may have changed since: the sources are on the
> [References](../course/references.md) page.

"Should I use ChatGPT or Claude for this?" is one of the most common
questions about AI, and the honest answer is that the differences are
smaller than the marketing suggests and change every few months. Still,
each tool has a character: things it does particularly well, things to
watch out for, and, most important for us, different rules about what
happens to your data. One note on names before we start. A *tool*, such as ChatGPT or Copilot, is
the app you use; a *model*, such as GPT, Claude Opus, Gemini Flash or
Llama, is the engine inside. The same model can turn up in several tools:
Microsoft's GitHub Copilot, for instance, lets you pick models from OpenAI,
Anthropic and Google. We deliberately don't list version numbers here,
because they change so often that any list would be out of date within
weeks.

#### Why they differ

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
(*Which data may go where?*) come first. There is no single "best" one; they leapfrog each other every few months.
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

##### ChatGPT (OpenAI)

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

##### Claude (Anthropic)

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

##### Microsoft Copilot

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

##### Gemini (Google)

Gemini's strengths are handling very large amounts of material at once and
working with more than text: long PDFs, recorded lectures, audio and video.
It is woven into Google's products (Gmail, Docs, Drive, Android) and, like
the others, offers web research and image generation. Google has also
watermarked Gemini's output with SynthID since 2024. It's handy for long
documents and multimedia, and if you already work in Google's tools; the
same data rules apply as for the other consumer apps.

##### A European option

Mistral, a French company, offers its own assistant, Vibe (called Le Chat
until May 2026), and open models, and says it hosts data in the EU by
default. For a
European lab that can matter, although "EU-hosted" is not the same as
"approved for confidential data": the same institutional check applies.

#### Specialists: coding, images and research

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

#### Choosing

So how do you decide? In practice it comes down to the data, not the tool,
which is why this chapter covered the data first. Classify the data
(*Which data may go where?*). If it's confidential, use a local model, or
a cloud service your institution has approved for that class; if it's
restricted, no cloud tool at all. If it's public or made-up, pick the most capable tool for the
task. And there's a hybrid that deserves some emphasis, because it gives you
most of the benefit with almost none of the risk: describe your data's
*shape* to a strong cloud model ("a CSV with a `lipid` column and 24 sample
columns, log2 intensities, about 5% missing"), let it write and debug the
analysis code on a small made-up example, and then run that code yourself
on the real data. The model never sees a single real value, and you still
get its help where it's strongest.

##### Which tool? A decision tree

Put together, choosing comes down to two questions, always in this order:
first *what data is involved*, and only then *what you want to do*. The
tree below sums up this section.

![Decision tree: first ask what data is involved (restricted, confidential, or public/internal), then what you want to do, ending at a suitable tool](../figures/which_ai_decision_tree.svg)

*Which AI tool? First the data, then the task.*

<!-- speak: The decision tree starts with one question: what data does it involve? If it is restricted data, such as patient or donor data, the answer is no cloud AI: a local model only if the data agreement allows it, otherwise no AI at all. If it is confidential, such as unpublished results, use a local model like Ollama, or a tool the institution has approved for that data, such as Copilot with your work account. Only for public or internal material do you ask the second question: what do you want to do? For writing, explaining or brainstorming: ChatGPT, Claude, Gemini or Copilot. For code: GitHub Copilot or Claude Code. For questions about a pile of papers: NotebookLM with the PDFs. For long documents, audio or video: Gemini. For an image for slides or a poster: an image generator. And for a figure in a paper: BioRender, or draw it yourself. Whatever you choose: check the output, know where your data goes, and say how you used AI. -->

In words: for drafting or polishing text about public topics, any of the
general assistants will do, and Claude and ChatGPT are popular for writing.
For work that involves the organisation's own documents, Microsoft Copilot
with your work account is the natural choice, if the institution provides
it. Unpublished data goes to a local model or an institution-approved
tool, or nowhere; patient-related data never goes to a cloud tool at all. For R or Python code, GitHub Copilot or Claude Code in your editor
work best, and any general assistant is fine for a quick question.
NotebookLM with the PDFs is the tool for understanding a pile of papers,
Gemini for very long documents, audio and video, and an image generator for
an illustration on a slide or poster, while a figure for a paper is a job
for BioRender or your own drawing. And whichever you choose: check the
output (Module 4), know where your data goes (this chapter), and say how you
used it (the AI log on the *About this course* page).

<details class="think"><summary>Pause and think: you want help writing an R function that normalises your unpublished lipidomics matrix. Which tool, and how?</summary>

The data is confidential, so it doesn't go to a consumer cloud tool. But
the *code* isn't the data. Describe the shape of the matrix ("a lipid
column and 24 log2-intensity columns, about 5% missing"), let any strong
assistant write the function on a small made-up example, then run it
yourself on the real file. Or, if you have one, do the whole thing with a
local model. Either way, not a single real value leaves your laptop.

</details>

---

### How do I use it day to day?

So far this chapter has been about where your data goes and which tools
there are. Let's get practical: what can you actually use AI for on an ordinary Tuesday? The
honest answer is "more than you'd think, and less than the hype says". The
pattern that works is simple: use it where checking is easy and the cost of
a mistake is small, and be careful where checking is hard.

| Task | Works well? | What to watch out for |
|------|-------------|-----------------------|
| Explaining a concept, a method or an error message | Very well | Ask for the source; check anything you'll rely on |
| Writing and fixing R or Python code | Very well | Run it, test it, understand it before you use the result |
| Improving the wording of your own text | Very well | Keep your meaning; disclose AI use where required |
| Summarising a paper you've read or will read | Well | It can miss or invent nuance; check the key claims in the paper |
| Brainstorming (experiments, titles, explanations for a result) | Well | Treat ideas as a starting point, not as evidence |
| Finding and reading literature | With care | Search with tools that look up real papers; check every reference (see *Reading and finding the literature*, below) |
| Facts, numbers and statistics | Poorly from memory | Let it write code that computes them, or give it the source |
| Recent events and new papers | Poorly from memory | It only knows up to its training cutoff, unless it searches |
| Judging your own unpublished results | Depends on the data rules | Data classification first (*Which data may go where?*) |

<!-- speak: A table of everyday tasks. Explaining concepts and errors, writing and fixing code, and improving your own wording work very well, as long as you check and understand the result. Summarising papers and brainstorming work well, but check key claims and treat ideas as a starting point. Finding literature works only with care, using tools that cite real sources. Facts, numbers and recent events work poorly from memory: let it compute with code, or give it the source. And for your own unpublished results, the data rules come first. -->

Notice the column on the right. In every row, the useful version comes with
a way to check. That's the habit this course keeps coming back to: AI is a
fast, tireless, sometimes overconfident colleague. You'd happily let such a
colleague draft your code or tidy your English, and you'd still read what
they wrote before it goes into a paper.

> **Tip:** start small. Pick one task you do every week (writing a
> plotting script, drafting an email, summarising a paper for journal club)
> and use AI for that one task for a month. You'll learn its strengths and
> quirks much faster than by trying everything at once.

<details class="think"><summary>Pause and think: which of your own weekly tasks would be a good first one to try with AI, and how would you check the result?</summary>

There's no single answer, but good first tasks share two features: you do
them often, and you can quickly see whether the result is right. Writing a
ggplot script is a great example: the plot either looks right or it
doesn't. Summarising a paper you've already read is another: you know what
it should say. A poor first task is one where checking is as much work as
doing it yourself, like "find me all papers on CCR7 in lipid rafts".

</details>

#### Reading and finding the literature

For most of us, the literature is where AI could save the most time, and
also where it can do the most quiet damage, so it deserves a closer look.
It helps to split "literature work" into three jobs: finding papers,
understanding them, and checking what they say.

Finding is where a general chatbot is weakest. Asked from memory, it writes
references the way it writes everything else, as plausible text, which is
exactly how the colleague in Module 1 ended up with three papers on a
lipid transporter that don't exist. For finding, use tools that search a real
database and show you what they found: PubMed itself, Semantic Scholar, or
AI search tools built on top of the literature, such as Elicit, Consensus
and Scite, which look up actual papers and quote from them. The research
modes of ChatGPT, Gemini and Claude also search the web before they answer
(Module 7 looks at those). Keep in mind that each of these searches its own
index, often mostly abstracts and open-access papers, so none of them is
complete. They're good for getting into a topic, not a replacement for a
proper systematic search.

Understanding is where AI shines. It can explain a method from a
neighbouring field in plain language, summarise a long review before journal
club, translate a dense paragraph of statistics, or answer questions about
a set of PDFs you give it; NotebookLM is built for exactly that, and
answers only from the documents you upload, with a reference to the
passage it used. The catch is that summaries smooth things over: limitations,
small sample sizes and "in mice only" are the first things to disappear. For
any paper you'll actually cite or build on, read at least the abstract,
the figures and the methods yourself.

Checking is the step you can't skip. Every reference an AI gives you gets
a click: does the DOI or PubMed ID exist, and is it the paper the AI says it
is? Then the harder part: does the paper really say what the AI claims? A
very common mistake is a real paper cited for something it doesn't show.
And mind the data rules here too: a published PDF is public, but an
unpublished manuscript, a collaborator's draft or a paper you are reviewing
never goes into a cloud tool (*Which data may go where?*).

#### Habits for your first weeks

A few habits make the first weeks with these tools smoother; they're the
things we would have liked someone to tell us at the start. Talk to an AI
like a smart colleague who just walked in: give the background, say what
you want, and say in which format you want it (Module 3 turns this into a
real skill). Ask it to explain its answer, or to list what it's unsure
about. When your code breaks, paste the error message: it's surprisingly
good at that. Start a new chat for a new topic, with a short summary of
what matters, because long rambling chats make it worse rather than better.
Check anything you'd put in a paper, from numbers and references to gene
and lipid IDs. And keep the prompts that worked well; Module 5 shows how to
make that a habit.

> **Tip:** let it ask the questions. End a bigger request with "Before you
> start, ask me anything you need to know." Instead of quietly filling the
> gaps with guesses (which organism? which thresholds? R or Python?), the
> model asks, and its questions often show you what you forgot to say.

> **In short**
> - Cloud tools send your text and files to the provider; settings only decide what happens afterwards. A model that really runs locally keeps everything on your computer.
> - Four data classes: public, internal, confidential, restricted. When in doubt, one class higher; classify before you paste, and send structure, not data. Removing identifiers doesn't lower the class.
> - Choose a tool by data first, then by task; a strong pattern is "cloud writes the code, you run it locally".
> - Use AI where checking is easy and mistakes are cheap; be careful with facts, numbers and references.

---

## 2. The bigger picture

### Can you tell what AI made?

> **AI-researched · current information (checked 8 October 2026; the EU timeline and Anthropic's rollout re-checked 27 December 2026)**
> Like *Which tool should I use?*, this section was researched with the help
> of Claude, from the companies' and regulators' own documentation and
> independent coverage; the sources are on the
> [References](../course/references.md) page.

So far we've looked at what goes *into* AI tools. There's also a question
in the other direction: once a text, image or figure has been made with AI, can anyone
tell? In the course of 2026 this stopped being a theoretical question: one
after another, the big AI companies have started invisibly marking what
their models produce, largely because a new EU law requires it. For us that matters in two
directions. Text and images we generate with Claude, Gemini or ChatGPT may
now carry a hidden mark. And when we review a manuscript, read a student
report or see a striking figure online, it helps to know what these marks
can and cannot tell you.

#### Three different things that often get mixed up

People say "AI detection" for three quite different techniques. Knowing
which is which is most of the battle.

| | Watermark | Provenance metadata (C2PA) | AI detector |
|---|---|---|---|
| What it is | A hidden statistical pattern **inside** the text, image or audio itself | A signed label **attached to** the file, describing where it came from | Software that **guesses** from style whether something looks AI-made |
| Who adds it | The AI company, while the model generates | The tool or camera that made or edited the file | Nobody; it is applied afterwards |
| Survives copy-paste? | Text: yes, it travels with the words | No: screenshots and re-saving usually strip it | Not applicable |
| How reliable | Good on long, unedited text; weakens with editing | Strong when present; proves little when absent | Unreliable and biased (see below) |
| Example | Google SynthID, Claude's text watermark, OpenAI textGrain | Content Credentials on images from ChatGPT, Azure, Pixel phones | The many "AI checker" websites |

<!-- speak: The table compares three things that often get mixed up. A watermark is a hidden statistical pattern inside the content itself, added by the AI company while the model generates; for text it travels with the words when you copy them, and it is fairly reliable on long, unedited text. Provenance metadata, using the C2PA standard, is a signed label attached to a file saying where it came from; it is strong when present, but screenshots and re-saving usually strip it. An AI detector is software that guesses from writing style whether something looks AI-made; these are unreliable and biased. -->

#### How a text watermark works

The idea is surprisingly simple, and it follows directly from how models
write (Module 1, *How does it write?*; Module 3 looks at this choosing step in detail). At every step, a model chooses
the next word from many reasonable options. A watermark replaces the
ordinary random choice with a choice steered by a **secret key**: among
words that are about equally good, it consistently prefers the ones the key
points to. A reader can't see any difference. But someone who has the key
can check a text and count how often the "preferred" words were chosen. In
human writing that happens by chance about half the time; in watermarked
text, far more often. With enough words, the statistics become convincing.
(This is the simplest version of the idea; production systems such as
SynthID use a refined variant of it, with a different way of scoring.)

Several things follow from this. Nothing is added to the text, no hidden
characters or special spaces: the watermark *is* the word choice. Length
matters, because a sentence or two isn't enough evidence, while a few
hundred words usually is. Editing erodes it: every word you change removes a
bit of the signal, so light edits usually leave enough, but a full rewrite,
a translation or heavy paraphrasing does not. Facts and code carry little
watermark, because when there's only one right answer, such as a number, a
gene name or a line of code, there is no choice to steer. And only the key
holder can check: each company has its own key, so Google can check for
Gemini text but not for Claude text, and the other way round. The idea was proposed in 2022 by Scott Aaronson while working at OpenAI,
worked out publicly by Kirchenbauer and colleagues
([2023](https://arxiv.org/abs/2301.10226)), and turned into a production
system by Google DeepMind as **SynthID-Text**
([Dathathri et al., *Nature* 2024](https://doi.org/10.1038/s41586-024-08025-4)),
which was also released as open source.

#### Why now: the EU AI Act

Article 50 of the EU AI Act, whose transparency obligations apply from
**2 August 2026**, requires providers of generative AI to mark output
(text, images, audio and video) "in a machine-readable format" so that it
can be detected as AI-generated. People who publish deepfakes, or AI-made
text on matters of public interest without human editorial review, must
label them visibly. Systems that were already on the market before that
date got a transition period until 2 December 2026 to add the marking,
which is why the companies rolled it out in stages over the autumn. To make this practical, the European Commission published a voluntary
**Code of Practice on Transparency of AI-Generated Content** on
10 June 2026. By the end of July 2026 about 190 organisations had signed
it, and the list has kept growing since; on the AI-provider side the
signatories include Anthropic, Google, Meta, Microsoft, Mistral and OpenAI. The code asks for machine-readable marking
and detection that is "effective, interoperable, robust and reliable as
far as technically feasible", but leaves the exact technique to the
companies. That is why their approaches differ.

#### What the major companies do (late 2026)

Anthropic watermarks Claude's text invisibly, using an approach based on
Google DeepMind's SynthID-Text. It announced this on 14 August 2026:
models launched from 2 August 2026 onwards are marked from the start, and
the older models were added during the transition period. By December 2026
Anthropic's help page lists all current models and most recent older ones
as watermarked, with the caveat that on some older models the mark may be
unreliable when settings such as the temperature are changed from their
defaults. Anthropic applies the watermark worldwide, not only in the EU,
because it says it doesn't yet have a reliable way to limit it by region.
Files Claude generates, such as images and SVGs, get a signed C2PA Content
Credential in their metadata, which you can check with the Claude Content
Checker (claude.com/check-content); that tool checks files, not pasted
text. A detection
service is in private preview for eligible organisations: regulators,
researchers, media, fact-checkers, educational institutions, and companies
with their own compliance duties. Anthropic is also clear about what a
watermark does *not* mean: it only shows that Claude was likely involved at
some point. It can't tell "Claude wrote this" from "Claude heavily edited
this", carries no information about who used it, and says nothing about
ownership or authorship. Anthropic signed the EU code in July 2026.

Google has watermarked text from the Gemini app and web experience with
SynthID-Text since 2024, and that method is the one others build on. Images,
video and audio get SynthID watermarks plus C2PA Content Credentials, and
Pixel 10 phones even add Content Credentials to every photo taken with the
camera app. The public SynthID Detector portal and the Gemini app can check
images, video and audio for Google's watermark (and some partners' content).
Checking pasted *text* is not offered to the public; that's mainly
available as developer tooling.

OpenAI built a text watermark years ago but didn't release it; in 2024
the *Wall Street Journal* reported internal debate, partly over concern that
users would turn away. In October 2026 OpenAI announced **textGrain**, its
own method, which according to press coverage of the announcement performs
at least as well as SynthID-Text in OpenAI's own tests. It is being added
to ChatGPT and Codex text in the EU, while outside the EU it is opt-in for
API customers rather than a global default. OpenAI published a technical
report and, again according to that coverage, plans to open-source the
method.
It is also open about the limits: short passages, code, heavy paraphrasing
and translation can make the watermark undetectable, detection rates differ
by language, and the detector is initially only available to approved
researchers and expert organisations. Generated images have carried C2PA
Content Credentials since 2024, the year OpenAI joined the C2PA steering
committee.

Microsoft applies a cryptographically signed C2PA Content Credential,
stating that it is AI-generated, to every image made through Azure OpenAI.
Microsoft is a founding member of C2PA and signed the EU code. Meta labels AI-generated images on its platforms ("AI info") and adds
invisible watermarks and metadata to images made with Meta AI. It has also
released open-source watermarking research tools: Video Seal for video and
AudioSeal for speech. Meta signed the EU code in late July 2026, but we
found no confirmed information about text watermarking for Llama or the
Meta AI app. And open-weight models you run yourself, such as Llama on your
own laptop, carry no watermark at all unless you add one.

#### What the research says: useful, but not proof

Watermarks are a genuine improvement over guessing, but the scientific
literature is clear about their limits. Paraphrasing weakens them: studies
show that rewriting watermarked text with another AI model can push
detection rates down sharply, especially when it's done repeatedly
([Sadasivan et al. 2023](https://arxiv.org/abs/2303.11156);
["Watermark under Fire", 2024](https://arxiv.org/abs/2411.13425)). It
isn't all-or-nothing, though: with enough text, several hundred tokens or
more, a watermark often still shows after a single round of paraphrasing
([Kirchenbauer et al. 2023, "On the reliability…"](https://arxiv.org/abs/2306.04634)).
Watermarks are designed to catch everyday, unmodified use, not a determined
person. There's also a more basic problem: nobody outside the companies can check
them yet. A September 2026 analysis points out that no public tool can test
the deployed systems, so neither the companies' quality claims nor critics'
worries can currently be verified independently, and the authors call for
shared evaluation protocols and audits
([Nemecek et al. 2026](https://arxiv.org/abs/2609.09604)).

AI detectors that merely *guess* are worse still: unreliable and unfair.
Style-based detectors misclassified more than half of essays by non-native
English writers as AI-generated, while nearly all essays by native speakers
were classified correctly, and simply asking an AI to polish the wording
also fooled them
([Liang et al., *Patterns* 2023](https://doi.org/10.1016/j.patter.2023.100779)).
Finally, absence proves nothing. No watermark can mean human writing, a
model without watermarking (such as a local model), or text that was edited
enough, and missing metadata usually just means someone took a screenshot.

#### What this means for us

For our own work, it's simplest to assume that AI-generated text may carry a
watermark. If you use Claude, Gemini or (in the EU) ChatGPT to draft text,
the words it chose can carry a signal, even after you copy them into a
manuscript. That's fine; it just means honesty is also the practical choice.
And a watermark is not a disclosure: journals and funders still expect you to
state how AI was used, whichever tool you used and whether or not it
watermarks (the *About this course* page explains the AI log habit).

When judging other people's work, never use AI detectors. The evidence says
they are wrong too often, and wrong in a biased way; if you have doubts
about a text, talk to the person. For images and figures, you can look for
Content Credentials, for example with the free verify tool at
contentcredentials.org: their presence is informative, their absence is
not. And remember that local models aren't marked at all. A model that
runs on your own laptop keeps your data private, and its output carries no
watermark, but the responsibility to disclose stays exactly the same.

<details class="think"><summary>Pause and think: a student's report is flagged as "87% AI-generated" by an online checker. What do you do?</summary>

Not much with the score. Style-based detectors are unreliable, and biased
against non-native English writers, so the number isn't evidence. If you
have real doubts, talk to the student about how they wrote it and what
tools they used. And make sure your group's expectations about AI use and
disclosure are clear in advance, so the conversation is about agreements,
not accusations.

</details>

---

### What are people debating?

AI isn't just a tool; it's also one of the big public debates of the
moment. You'll hear about it in the news, at conferences and at the coffee
machine, and as scientists we're often asked what we think. This section
gives you a short, honest overview of the main conversations, so you can
join them with more than a gut feeling. None of them has a simple answer. The first, and for day-to-day research the most important, is
*reliability*. Language models produce fluent text whether or not it's true
(Module 1, *Why does it make things up?*), and assistants tend to agree with you too
easily, a side effect of being trained on what people prefer
([Sharma et al. 2023](https://arxiv.org/abs/2310.13548)). That's why
checking runs through the whole course.

Closely related is *bias*. Models learn from text written by people, so
they also learn our biases: about gender, about which groups and diseases
get studied, about which languages count. AI detectors, for example, flag
text by non-native English writers far more often (*Can you tell what AI made?*). In research,
bias can also mean that a model favours well-studied genes and pathways,
simply because they appear more often in its training data. Then there's *copyright and training data*. Models are trained on enormous
amounts of text and images, much of it copyrighted, usually without asking
the authors. Several authors, artists and news organisations have taken AI
companies to court over this (*The New York Times*, for example, sued
OpenAI and Microsoft in December 2023), and the legal questions are still
open. For us it raises two practical points: be careful presenting
AI-generated text or images as fully your own, and know that what you
upload may, depending on your account settings, be used for training.

The *energy and environmental cost* is harder to pin down. Training and
running large models takes a lot of electricity, and data centres use water
for cooling, but estimates of what one question costs vary widely between
studies and are disputed, and models are getting more efficient. A fair
takeaway is that AI use isn't free for the planet, so it's worth using it
where it actually helps, and a small local model is often enough for simple
tasks. On *authorship and scientific integrity*, journals and research codes agree
on a few points. An AI tool can't be an author, because it can't take
responsibility for the work. You must say how you used AI. And you remain
responsible for every word, number and figure
([ICMJE recommendations](https://www.icmje.org/recommendations/); see also
the References page). Some uses, like AI-generated images in figures, are
not allowed at all by some journals. What the main journals and funders,
including NWO and the ERC, say in detail is on the Extra reading page
[AI in papers, grants and review](../course/ai_in_papers_and_grants.md).

There's also the question of *skills and over-reliance*. If AI writes all
our code and summarises all our papers, do we still learn to do it
ourselves? There's a real risk of "deskilling", especially for students and
early-career researchers who are still building the expertise needed to
spot mistakes. A good rule of thumb: use AI to go faster at things you can
already judge, and be careful using it for things you can't yet judge. Finally, there's *who controls it*. The most capable models are made by a
handful of large companies, mostly in the United States, which raises
questions about dependence, prices, and where our data ends up. Open-weight
models that run locally (*Where does my data go?*) and EU rules like the AI Act
(*Can you tell what AI made?*) are partly answers to that.

> **Coffee note:** you don't have to have a firm opinion on all of this.
> But "it depends, and here's on what" is a much better answer at a dinner
> party than either "AI will save us" or "AI is useless".

<details class="think"><summary>Pause and think: a PhD student asks whether they're allowed to use ChatGPT to write the discussion of their paper. What would you tell them?</summary>

Something like: you may use it as a tool, but the thinking and the
responsibility stay yours. Check the journal's policy and say in the paper
how you used it. Never let it invent results or references. And be honest
with yourself about whether you're using it to go faster at something you
can already do, or to avoid learning something you still need to learn.
Writing a discussion is exactly where a young scientist learns to think
about their own results, so that second question matters here.

</details>

> **In short**
> - Watermarks, provenance labels and AI detectors are different things. A watermark suggests AI involvement but never replaces disclosure, and a detector should never judge anyone's work.
> - The big debates: reliability, bias, copyright, energy, authorship, deskilling and who controls the technology.
> - AI is never an author: disclose how you used it, and stay responsible for the result.

---

## 3. Summary and what's next

### Chapter summary

We began on the bike home, with a table that maybe shouldn't have been
pasted. Following the data gave the answer. Cloud assistants such as
ChatGPT, Claude, Gemini and Copilot are the strongest tools we have, and
they all send your prompt to the provider's servers; accounts and contracts
only decide what happens to it there. A model that runs on your own
computer is weaker and slower but keeps everything on your laptop, and it
never changes unless you change it. Whether the pasted table was a problem
therefore depends on what was in it: four data classes, from public to
restricted, and five habits tell you what may go where, and removing the
sample codes would not have changed the class.

Only then did we look at the tools themselves, each with its own
character, plus specialists for code, images and literature, and a decision
tree that always asks "what data?" before "what task?". The pattern that
gives most of the benefit with almost none of the risk is to send the
*shape* of your data, let a strong model write the code, and run it
yourself. In daily use, AI is most useful where checking is easy and
mistakes are cheap: explanations, code, wording, brainstorming.

Then we looked in the other direction. In the course of 2026, the big
providers started to put an invisible watermark in what their models write,
largely because of the EU AI Act. Watermarks are useful but limited,
provenance labels disappear with a screenshot, and AI detectors are too
unreliable and biased to judge anyone's work. None of it replaces simply
saying how you used AI. And all of this sits in the middle of big debates
about reliability, bias, copyright, energy, authorship and over-reliance,
none of which has a simple answer, but all of which you can now join with
more than a gut feeling.

**Key points**

- Cloud means stronger reasoning and your data leaves the machine; local means weaker reasoning and your data stays put.
- Settings and contracts decide retention and training use, never whether the data is sent.
- Data classification decides the tool, not convenience; when in doubt, one class higher, and removing identifiers does not lower the class.
- Send structure, not data: describe the table, let the model write the code, run it yourself.
- AI text may carry an invisible watermark; it shows likely AI involvement, not authorship, and never replaces disclosure.
- Use AI where checking is easy; be careful with facts, references and anything recent.
- AI is never an author: disclose how you used it, and stay responsible for the result.


### Looking ahead

You now know where your data goes and what you may show to which tool.
Module 3 is about the other half: how you *ask*. It starts by following
your prompt through the model, from temperature to the context window and
why the model has no memory of you, and then treats prompt engineering as
a real skill, with the research behind it. The same model can give a vague,
partly invented answer or a precise, checkable one, depending almost
entirely on the prompt. Prefer a quick recap first? There are [slides for this module](slides.md).


---

## Exercise: classify before you paste

Two small things to do, about 20 minutes together, with nothing to install.
The first is on paper and works best with a colleague, because the
interesting part is where you disagree. The second is a look at an account
you already have.

Start with the classification. Below are ten things someone in our lab
might want to show an AI assistant. For each one, write down its data class
(public, internal, confidential or restricted), and then what you would do:
paste it into a cloud assistant as it is, send only its structure or a
made-up example, keep it to a local model or an institution-approved tool,
or not use AI at all.

1. The methods section of a paper your group published last year.
2. The same section in the draft of your next manuscript.
3. An R script that reads `/home/jdoe/CCR7_KO_unpublished/lipids_final.csv`,
   with no data in it.
4. A traceback that contains `ValueError: could not convert 'P-0231_LN_d3'`.
5. A lipidomics table downloaded from MetaboLights.
6. Your own unpublished lipidomics matrix from mouse BMDCs, with sample
   names S01 to S24.
7. RNA-seq counts from donor lymph nodes, with the donor codes replaced by
   random IDs.
8. A manuscript a journal has asked you to review.
9. A grant proposal you are writing, before submission.
10. A list of the twenty most changed lipid classes from your unpublished
    experiment, with direction of change but no values.

<details class="think"><summary>Compare with our answers (after you've written down your own)</summary>

(1) Public: anything goes. (2) Confidential until it's published: an
approved tool, or ask for help with the wording of a single sentence that
gives nothing away. (3) The code is internal, but the path gives away a
username and an unpublished project: scrub the path, then it can go to a
cloud assistant with training switched off. (4) Looks harmless, but the
error message contains a sample ID, and possibly a patient-derived one:
remove it before you paste. (5) Public. (6) Confidential, even with neutral
sample names: describe its shape or make a synthetic stand-in, and run the
code yourself. (7) Still restricted. Replacing the donor codes lowers the
risk but not the class: pseudonymised donor data is still personal data, so
no cloud tool, and a local model only if the data agreement allows it.
(8) Never: it isn't yours to share, and most journals forbid it. (9)
Internal by our table, but treat it as one class higher if it contains
unpublished results or a collaborator's ideas. (10) The in-between case
worth arguing about: it is aggregated and carries no values, but it is
still an unpublished result, so confidential. An approved tool, or ask the
PI.

If you and a colleague disagreed on some of these, that's the point of the
exercise, not a failure. Note which ones, and ask the data steward.

</details>

Then check your own settings. Open one AI account you actually use and go
through the checklist in *Accounts and contracts*: is training on your data
switched off, how long are conversations kept, which account type is it,
and which connected services does it have? Write down what you found and
today's date, for example in your AI log. If you don't have an account, or
aren't sure which assistant you may use for work, find that out instead:
it's the more useful answer.

**Done when** you have a class and a decision for all ten items, you know
where you and a colleague (or our answers) disagreed, and you have noted
the settings of one account with the date.

---

**Next:** [Module 3 – Prompting & Context](../module_03_prompting_and_context/README.md)

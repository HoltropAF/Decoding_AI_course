# Local models, one step further

Here's a situation from our own lab. A colleague runs `llama3.1:8b` in
Ollama on a laptop and pastes in a long protocol: twelve pages of an LC-MS
method, followed by the question *"Which column temperature do we use?"*
The answer is confident and wrong. Asked again, the model doesn't seem to
know the protocol mentions a column at all. Nothing crashed, and no warning
appeared in the chat. The model simply never saw the first pages.

Module 2 (*Where does my data go?*) explained what a local model is, what
quantisation does and roughly how much memory you need, as part of the
choice between cloud and local. That idea is all the course itself asks of
you. This page is the single place for everything about actually running a
model yourself: a short optional first run, and then the choices that
matter once you use local models for real work. Which version of a model
should you download? Why is memory about more than the model file (and how
does that explain the protocol above)? Which model are you allowed to use,
and how do you find out whether it's good enough for your task?

> **It's okay:** nothing on this page is needed to follow the course. No
> module, exercise or self-check asks you to install or download anything.
> You can read the page without a local model, and it still tells you what
> to ask when a colleague says "we ran it locally".

---

## Want to try it? An optional first run

If you're curious what a model on your own laptop feels like, this is the
shortest route. It takes about half an hour, most of it waiting for a
download, and needs roughly 5 GB of free disk space and a laptop with 16 GB
of memory to be comfortable. Skip it freely; parts 1 to 3 below make sense
without it.

> **AI-researched · current information (checked 27 December 2026)**
> Ollama changes quickly: the version tested for this course was 0.40.16.
> Its documentation site couldn't be opened while this page was checked, so
> the defaults below come from search results of those pages. If something
> looks different on your screen, the [Ollama documentation](https://docs.ollama.com/)
> is right and this page is out of date.

### How do I install it and get a model?

Download the installer for Windows or macOS from
[ollama.com/download](https://ollama.com/download) and run it. You get a
small chat app and, underneath it, a program that serves models on your own
computer at the address `http://127.0.0.1:11434`. That address means "this
machine"; it's what the course scripts talk to.

Then fetch one small model. In a terminal (PowerShell on Windows, Terminal
on a Mac), type:

```bash
ollama pull llama3.1:8b
ollama run llama3.1:8b
```

The first line downloads about 4.9 GB once. The second opens a chat in the
terminal; type `/bye` to leave it. The chat app does the same with a
window instead of a terminal. On a laptop with 8 GB of memory, take a
smaller model such as `llama3.2:3b` (about 2 GB) instead. Expect it to be
slower and a good deal less capable than the cloud assistants you know.
That difference is the most useful thing the first run teaches you.

### What are the two catches?

The first is the one from the opening story. To save memory, Ollama starts
a model with a context window far shorter than the model's maximum: on any
computer with less than 24 GiB of graphics memory, which means nearly every
laptop, it's 4,096 tokens, about five pages. A longer text loses its
beginning without any message in the chat. Part 2 explains why and how to
change it; for now, just don't paste in anything long.

The second is newer, and it matters more. "It runs in Ollama" used to mean
"it runs on my computer". Since late 2025 that's no longer guaranteed,
because Ollama also offers **cloud models**: models too big for a laptop
that run on Ollama's servers and only *look* local. You talk to them
through the same app and the same local address, but your prompt is sent
to ollama.com. As of December 2026 you can recognise them by the word
`cloud` in the tag (for example `gpt-oss:120b-cloud`), by the fact that
they ask you to sign in to an Ollama account, and in `ollama list`, where
a cloud model takes up no disk space. Ollama's
[cloud documentation](https://docs.ollama.com/cloud) also describes how to
switch cloud features off altogether.

> **Watch out:** check that a model is local before you trust it with
> anything confidential. A model you pulled yourself, that has a size of
> several gigabytes in `ollama list` and still answers with the Wi-Fi off,
> is local. Anything with `cloud` in its name is a cloud service like any
> other, and Module 2's rules for cloud tools apply to it.

<details class="think"><summary>Pause and think: a colleague says "the analysis is safe, I used Ollama". What two questions do you ask?</summary>

Which model exactly, and where did it run? "Ollama" names the program, not
the place. If the tag contains `cloud`, or the program was pointed at a
server somewhere else, the data left the laptop. And if it was local: how
long was the text, and what was the context length set to? A local model
that silently read only the last five pages is private, and wrong.

</details>

### How do I run the two course scripts?

The course has two small Python scripts for those who want to go one step
past the chat window. They're optional extras; the modules they belong to
have a version without any code. Both need Python 3.10 or newer, and both
talk to Ollama on your own computer unless you tell them otherwise.

`course/local_models/test_ollama_local.py` is the smoke test. It checks
that Ollama is running, sends one immunology question to the model and
reports how fast the answer came. Install its one dependency and run it
from the repository folder:

```bash
python -m pip install requests
python course/local_models/test_ollama_local.py
python course/local_models/test_ollama_local.py --list
python course/local_models/test_ollama_local.py --model llama3.2:3b --prompt "What does CCR7 do in dendritic cells?" --stream
```

Without options it uses `llama3.1:8b` and a built-in question. `--list`
shows the models you have and stops; `--model` and `--prompt` choose
another model or question; `--stream` prints the answer word by word as it
is generated; `--temperature` sets the randomness (0.2 by default). With
`--backend sdk` it uses Ollama's own Python package instead of plain web
requests, which needs `python -m pip install ollama` first. At the end you
get a short summary: tokens in and out, loading time and tokens per
second. A handful of tokens per second, slower than you read, is normal
on an office laptop without a graphics card; a recent Mac or a graphics
card is many times faster.

`course/local_models/extract_deg_pathways.py` belongs to Module 4 (*How do
I get answers my code can read?*). It takes a list of differentially
expressed genes, asks the model to group them into pathways, and insists
on an answer in a fixed JSON format, which it then checks: no gene may
appear that wasn't in your list, and the direction of each pathway has to
match the fold changes. If the check fails it sends the error back and
asks again. The prompt is built from the template
`course/local_models/structured_bio_prompt.json`, which has to sit in the
same folder.

```bash
python -m pip install requests pydantic
python course/local_models/extract_deg_pathways.py --dry-run
python course/local_models/extract_deg_pathways.py
python course/local_models/extract_deg_pathways.py --no-schema --output pathways_noschema.json
```

`--dry-run` only prints the assembled prompt and needs no model at all, so
it's a good first look. Without options the script runs on a small,
made-up gene list (LPS-stimulated dendritic cells) and writes
`pathways.json`, which also records the model, the settings and the number
of attempts. `--input my_degs.csv` reads your own table with the columns
`gene`, `log2FoldChange` and `padj`; `--max-genes` limits how many genes
are sent (60 by default); `--no-schema` switches off the enforced format
so you can see how much more often the answer breaks; `--organism` and
`--comparison` change the description in the prompt; `--model`,
`--temperature` and `--output` do what they say. This script sets the
context window itself, to 8,192 tokens (`--num-ctx`), so the catch above
doesn't bite here.

> **Watch out:** both scripts send your text to whatever `--host` points
> at, and they warn you when that isn't your own machine. They can't tell
> a cloud model from a local one, though: if you pass a model with `cloud`
> in its tag, the request still goes to your own Ollama first and from
> there to ollama.com. Use real data only with a model you know is local,
> and only data your lab's rules allow.

> **In short**
> - Trying a local model is optional: install Ollama, pull one small
>   model, chat.
> - By default it reads only about five pages, and drops the rest without
>   telling you.
> - "Ollama" doesn't guarantee "local" any more: check for `cloud` in the
>   tag before you paste anything confidential.

---

## 1. Which version should I download?

### What do all those letters in the name mean?

Look up a model in the Ollama library or on Hugging Face and you'll find
not one download but a dozen: `q4_0`, `q4_K_M`, `q5_K_M`, `q6_K`, `q8_0`,
`fp16`. These are the same model, quantised to different levels. Module 2
described quantisation as rounding every number to fewer bits; the name
tells you how much rounding was done and how.

The number after the `q` is roughly the bits per weight, so `q4` is about 4
bits and `q8` about 8. The `K` marks the newer "k-quant" method, which
works in small blocks with their own scale and, importantly, doesn't treat
all parts of the model the same: the parts that matter most for quality
keep more precision than the rest. The letter at the end (`S`, `M`, `L`
for small, medium, large) says how generous it is with that extra
precision. And `fp16` is the unrounded original, 16 bits per weight.

### How much quality do I lose?

Less than you might fear, down to a point. The measurements published
alongside llama.cpp, the open-source engine that Ollama and LM Studio were
built on, and repeated in many comparisons since, show a consistent pattern. At 8 bits, a model is
practically indistinguishable from the original. At 5 and 6 bits the loss
is barely measurable. At 4 bits with the k-quant method (`q4_K_M`) it is
small, and that is why it's the default most libraries give you. The old
`q4_0` method loses several times more at the same size, and below 4 bits
quality drops noticeably: models start to lose track of instructions and
facts.

Those measurements are mostly of how well the model predicts ordinary
text, which isn't the same as how well it does *your* task. Precise tasks
(extracting numbers from a table, following a strict output format, code)
tend to suffer first. So the rule of thumb is simple: take `q4_K_M` as the
default, choose `q5_K_M`, `q6_K` or `q8_0` if your memory allows and the
task is precise, and stay away from anything below 4 bits unless nothing
else fits.

> **Tip:** `ollama show llama3.1:8b` tells you which quantisation you
> actually have, together with the model's maximum context length. Other
> versions are pulled by tag, for example
> `ollama pull llama3.1:8b-instruct-q8_0`.

<details class="think"><summary>Pause and think: would you rather run a 14B model at 4 bits or an 8B model at 8 bits, if both fit?</summary>

Usually the bigger model at 4 bits: a larger model loses less from
quantisation than a smaller model gains from extra precision. The
exception is a task where exactness matters more than knowledge, such as
copying numbers faithfully; there it's worth testing both on a few real
examples. Part 3 shows how.

</details>

> **In short**
> - The tag says how the model was rounded: `q4_K_M` is the usual default,
>   `q8_0` practically the original.
> - Below 4 bits, quality drops noticeably.
> - Precise tasks suffer first; test before you trust a low-bit version.

---

## 2. Why is memory about more than the model?

### What else needs memory?

Module 2 gave rules of thumb for how much memory a model needs. Those cover
the model file. But while it runs, a model needs a second chunk of memory
that grows with the length of the conversation: the **KV cache**. For
every token in the context window, every layer keeps two lists of numbers
(the "keys" and "values" its attention step looks back at). That's what
lets the model consult the start of your text without recalculating it for
every new word.

It adds up quickly. For Llama 3.1 8B the cache takes about 128 KB per
token. A context of 8,000 tokens therefore costs about 1 GB on top of the
model, 32,000 tokens about 4 GB, and the model's full 128,000 tokens about
16 GB: three times the model itself. And the runtime reserves that memory
up front for the context length you set, whether you use it or not.

### Why did the model miss the start of the protocol?

Because, to keep memory in check, local runtimes start with a context
window much shorter than the model's maximum. Ollama picks its default
from the graphics memory it finds: 4,096 tokens, about five pages of text,
below 24 GiB, and 32,000 or more only on workstations with more than that
(as of December 2026). A laptop gets the short one. When your text is
longer, the beginning is quietly dropped. The chat shows no error message
(there is a line in Ollama's log file, where nobody looks); the model just
answers from what it can still see. That is what happened with the
protocol: twelve pages is easily more than the default window, so the
first pages, with the column details, were gone before the question was
asked. The "lost in the middle" effect in Module 3 was about a model paying less
attention to parts of a long text; this is worse, because the part simply
isn't there.

The fix is to set the context length yourself. In an Ollama terminal
chat, type `/set parameter num_ctx 16384`; in the Ollama app it's the
context length slider in the settings; in a script, pass `num_ctx` in the
request options; in LM Studio, it's the context length slider when you
load a model. `ollama ps` shows the context length of the model that is
loaded right now, so you can check that your setting arrived. Then do the
arithmetic from above to make sure it fits in your memory, or the model
will slow to a crawl or fail to load.

> **In practice: a long document in a local model.** Situation: you want a
> local model to answer questions about a long protocol or paper. What to
> do: estimate the length (a page of dense text is roughly 700 to 900 tokens),
> set `num_ctx` comfortably above it, and ask one question about the first
> page before anything else. What to check: if it can't answer that one,
> the start is being cut off.

> **In short**
> - The KV cache grows with the context window and can outgrow the model.
> - Local runtimes use a short default window (4,096 tokens in Ollama on
>   a laptop) and silently drop the start of longer texts.
> - Set the context length yourself, and check it fits in memory.

---

## 3. Which model may I use, and is it good enough?

### Is "open" the same as "open source"?

Not quite. Most models you can download are **open-weight**: you get the
trained numbers, but usually not the training data or the full recipe, and
always under a licence. Those licences differ more than people expect.
OpenAI's gpt-oss models and many Qwen models come under Apache 2.0, a
standard permissive licence. Meta's Llama models have their own community
licence with an acceptable-use policy and extra conditions for very large
companies, which is why the Open Source Initiative doesn't call them open
source. Licences can even differ between sizes of the same family. For
research use in our lab these are rarely a problem, but if a tool you build
might be shared, sold or used in a clinical setting, read the licence on the
model card first, and note it in your project.

### How do I know it's good enough for my task?

Leaderboards won't tell you. They test general knowledge and reasoning on
public benchmark questions, which the models may well have seen during
training, and they rarely include anything that looks like a lipid table or
a methods section. The only reliable test is your own task. Module 4's
*How do I test a prompt?* describes the method; for choosing a model it
comes down to this. Collect ten real examples where you know the right
answer (made-up or public data, of course), run them through two or three
candidate models with the same prompt, and score the answers. Ten examples
take an afternoon and tell you more than any leaderboard.

Write down what you used while you're at it: the model name, the exact
tag (`llama3.1:8b-instruct-q4_K_M`, not just "Llama"), the context length
and the date. `ollama list` shows an ID for every model you have; that ID
changes if the model file changes, so it pins the exact version. The
course's own record of this kind is in the
[reproducibility guide](../docs/reproducibility.md). Module 2 mentioned
that a local model never changes unless you change it. That's only an
advantage for reproducibility if you record which one it was.

> **Coffee note:** speed depends mostly on memory bandwidth, not on how
> clever your processor is. That's why a laptop with a fast graphics card,
> or an Apple Silicon Mac with its shared memory, runs a model many times
> faster than an ordinary office laptop with the same amount of RAM.

<details class="think"><summary>Pause and think: two local models score 9/10 and 8/10 on your ten test examples. Is the first one better?</summary>

Not necessarily. With ten examples, one answer difference is well within
chance. Look at *which* examples each got wrong: if the second model's
mistake is harmless and the first model's mistake is a wrong number in a
results table, the scores are telling you the wrong story. Add more
examples if the choice matters.

</details>

> **In short**
> - Downloadable models are open-weight, under licences that differ; read
>   the model card if your tool will be shared.
> - Test candidate models on ten of your own examples, not on leaderboards.
> - Record the exact tag, context length and date for reproducibility.

---

## Further reading

- Ollama documentation: [context length](https://docs.ollama.com/context-length) (the defaults and how to change them), [cloud models](https://docs.ollama.com/cloud) (which models leave your computer, and how to switch that off), the [FAQ](https://docs.ollama.com/faq) (where models are stored) and the [model library](https://ollama.com/library), where each model lists its tags.
- llama.cpp: [quantisation tool and its README](https://github.com/ggml-org/llama.cpp/tree/master/tools/quantize), the source of most quantisation measurements.
- Hugging Face: [GGUF documentation](https://huggingface.co/docs/hub/gguf), the file format behind Ollama and LM Studio models.
- Open Source Initiative: [the Open Source AI Definition](https://opensource.org/ai), on what "open" should mean for AI models.

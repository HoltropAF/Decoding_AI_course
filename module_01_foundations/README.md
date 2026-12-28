# Module 1 · Foundations

This chapter is about one thing: understanding AI well enough to use it
with confidence. Not to build it, and not to become an expert, but to know
what is actually happening when you type a question into ChatGPT or Claude.
That is what lets you judge when to trust an answer and when to check it.

Why does that matter? Listen in at any lunch table in the institute and
you'll hear three kinds of stories. One colleague asked ChatGPT to
summarise a paper, and it did a brilliant job. Another asked it for
references on a lipid transporter and got three that don't exist. A third
pasted a table of unpublished results into a chat window last week, and has
been quietly wondering since whether that was okay. All three come down to
the same two questions: *what is this thing actually doing?* and *where does
my data go?* This chapter answers the first, and by the end of it you'll
see that the brilliant summary and the invented references come from
exactly the same mechanism. The second question, and the third colleague,
get a chapter of their own: Module 2.

We get there in two steps. First, **what AI is**: a whole family of
techniques, of which the chatbots are just one member. Then **how it
works**: how a language model writes, how it learned, and why that makes it
make things up. None of this needs a computer science background; if you
have ever explained a western blot to your family, you can handle it.

Part 2 is the heart of the course; its subsection *What's inside?* goes a
level deeper and is optional. If you hit an unfamiliar term, hover over any
word with a dotted underline for a quick definition, or open the
**Dictionary** in the sidebar.

> **In this chapter**
> - **What is AI?** Why AI is hard to define, the AI family from rules to LLMs, and the difference between predicting and creating
> - **How does it work?** Tokens, how a model writes and learns, why it makes things up, and what it's good and bad at
> - **Time:** about 50 minutes of reading, and ten to twenty minutes more if you want to try things
> - **You need:** nothing at all for the reading. If you want to try things, any chat assistant you may use for work (there is a paper version too)

One tip before you start: bring one example from your own work where you
used, or wanted to use, ChatGPT or Claude. We'll use those in the
discussion.

---

## 1. What is AI?

### What do we mean by "AI"?

Let's start with the word itself, because it is harder to pin down than
you'd think. "AI" gets used for almost anything these days, from a spam
filter to a chatbot that drafts your methods section, and there is no
single definition that everyone agrees on, not even among AI researchers.
Part of the problem is the second word. We don't have a precise definition
of *intelligence* in people either, so it's no surprise that "artificial
intelligence" is fuzzy too.

The term itself dates from 1955, when the computer scientist John McCarthy
and three colleagues proposed a summer workshop at Dartmouth College
([McCarthy et al. 1955](http://jmc.stanford.edu/articles/dartmouth/dartmouth.pdf)). Their
starting idea was that every aspect of learning and intelligence could, in
principle, be described so precisely that a machine could simulate it.
That was an ambition, not a definition, and the meaning of the word has
kept shifting ever since. There is even a name for one of those shifts, the
[*AI effect*](https://en.wikipedia.org/wiki/AI_effect): as soon as a computer can do something reliably, people stop
calling it AI. A chess computer beating the world champion ([IBM's Deep Blue,
1997](https://en.wikipedia.org/wiki/Deep_Blue_versus_Garry_Kasparov)), reading handwritten postcodes, planning a route, checking your
spelling: each of these was once "AI" and now feels like ordinary software.
Around 1970 the computer scientist [Larry Tesler](https://en.wikipedia.org/wiki/Larry_Tesler) summed it up as
"intelligence is whatever machines haven't done yet"; it is usually
misquoted as "AI is whatever hasn't been done yet", which makes the same
point. Today, in the news and at the coffee
machine, "AI" mostly means generative AI, or chatbots like ChatGPT.

So isn't there a scientific definition? There are several, and that is
exactly the problem. In 2007 the researchers Shane Legg and Marcus Hutter
collected about seventy published definitions of intelligence, from
psychologists, organisations and AI researchers
([Legg & Hutter 2007](https://arxiv.org/abs/0706.3639)). Their own summary
was that intelligence is an agent's ability to achieve goals in a wide
range of environments. The most widely used AI textbook, by Stuart Russell
and Peter Norvig, defines the field as the study of *agents* that perceive
their surroundings and act on them. And the OECD, an international
organisation of mostly Western countries, wrote a formal definition for
policy makers, updated in 2023, that the EU's own legal definition closely
follows. Each of these is careful and useful for its own purpose, but they
draw the line in different places, and none of them is the one everyone
uses. Biologists will recognise the situation: we work with "life" every
day, textbooks offer many definitions, and borderline cases such as viruses
are still debated.

In practice, then, the answer to "what is AI?" depends on who's asking. In
the broad textbook sense, a set of hand-written rules counts. The EU AI Act, which matters for us because it is the law in
Europe, is narrower ([Article 3](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)): an AI system is a machine-based system that *infers*
from its input how to produce outputs such as predictions, content,
recommendations or decisions, with some degree of independence. Under the
European Commission's guidance, a simple program that only carries out
rules written by people does not count, although an expert system that
reasons from encoded knowledge can. And a marketing department will call
almost anything AI if it helps sell it. For this course we use a practical
working definition: **AI** is an umbrella term for computer systems that do
things we would normally call "smart", such as recognising patterns, making
predictions, and understanding or producing language and images. Keep in
mind that it's an umbrella, not one technology: whenever someone says "AI",
it is worth asking *which kind*.

### What kinds of AI are there?

The clearest way to see what's under the umbrella is to take one lab
question and watch how each kind of AI would solve it. Let's say we have a
lipidomics run of around 200 samples, in which some samples look unusual.
These need to be flagged before analysis. The oldest kind of AI simply follows 
**rules**. Someone writes the logic by hand: "if the internal standard drops 
below 50%, or more than 20% of lipids are missing, flag the sample". This 
counts as AI in the broad sense, but the computer learns nothing; it just 
follows our rules; it is not really "intelligent". It is transparent and predictable, and only as good as 
the person who wrote the rules. *Answer to our question:* a list of samples 
that break the rules we thought of, and
nothing else.

With **machine learning (ML)**, the computer learns from examples. Instead of writing the
rules, we let the computer find the pattern in data. With labelled
examples, say a few hundred samples we already marked as "fine" or
"problematic", a **random forest** or a **support vector machine** learns
to tell them apart and labels new samples. Without labels, we can let the
data speak for itself: **principal component analysis (PCA)** squeezes all
lipid intensities into a few summary axes, and samples that land far from
the rest are flagged as outliers; **clustering** groups similar samples and
shows which ones don't fit any group. You have probably used ML already
without calling it AI. The catch: someone has to choose the features (here:
which lipids and QC measures go in) and, for the labelled kind, provide the
examples. *Answer to our question:* a list of flagged samples, ranked by how
unusual they look, plus a PCA plot you can inspect.

One step further, **deep learning** learns the features too. It uses **neural
networks**: many layers of simple calculations stacked on top of each
other, loosely inspired by neurons. The big difference with classic ML is
that the network can learn useful features from raw data by itself. For our
question, we could skip the feature table entirely and give a network the
raw chromatograms or spectra of all 200 samples. It learns what a normal
run looks like (a common design is an *autoencoder*, which learns to
compress and rebuild normal samples) and flags the runs it struggles to
rebuild: a drifting baseline, a shifted peak, a contamination we never
thought to write a rule for. That makes deep learning powerful for messy,
high-dimensional data, but it needs much more data and computing power, and
it is harder to see *why* it flagged a sample. *Answer to our question:* a
list of flagged runs, including problems nobody anticipated, but with less
explanation of why.

Everything so far *predicts*: a flag, a label, a score; which is why we call it predictive AI. **Generative AI** makes something new instead: its models are trained to produce new
content that looks like what they learned from: text, images, code, sound,
molecules. The question changes shape. Instead of "is this sample
unusual?", we can ask "write me a script that flags unusual samples, with a
PCA plot" or "generate realistic synthetic QC data so I can test my
pipeline". *Answer to our question:* not the flags themselves, but the code,
the plot or the test data to get them. And then there are **large language models (LLMs)**: generative models trained on enormous amounts of text (and code). Because
almost everything we do can be described in words, from analysis plans to
R code to email, they turn out to be useful for a surprisingly wide range
of tasks. Many current LLMs are also **multimodal**: they can read images,
PDFs and sometimes audio, so you can show one a screenshot of your PCA plot.
ChatGPT, Claude, Gemini, Llama, Mistral and Qwen are all LLMs, or apps built
on them. *Answer to our question:* describe the problem in words, paste the
QC summary table (if the data rules allow it), and ask "which samples look
unusual, and why?". You get an explanation in plain language, suggestions
for what to check, and the code to do it, all of which you then check,
because it may be confidently wrong.

| Level | How it answers "which samples look unusual?" | You get |
|-------|----------------------------------------------|---------|
| Rules | Applies thresholds someone wrote | Samples that break the known rules |
| Machine learning | Learns the pattern from examples or from the data's structure (random forest, PCA, clustering) | Ranked outliers and a plot |
| Deep learning | Learns what a normal raw run looks like and flags the rest | Unexpected problems, less explanation |
| Generative AI | Writes the code or creates test data | Tools to find the outliers |
| LLM | Discusses the problem in words and writes code | Explanation, suggestions and code to check |

<!-- speak: The table summarises how each kind of AI answers the same lab question: which samples look unusual. Rules apply thresholds someone wrote, and catch only the known problems. Machine learning learns the pattern from examples or from the structure of the data, with tools like random forests, PCA and clustering, and gives ranked outliers and a plot. Deep learning learns what a normal raw run looks like and flags the rest, finding unexpected problems but with less explanation. Generative AI writes the code or creates test data. And an LLM discusses the problem in words and writes code, which you then check. -->

Going down the list, the computer learns more by itself, needs more data,
handles messier input, and becomes harder to inspect. That last point is a
large part of why this course spends so much time on checking outputs.

#### How the family fits together

The figure below puts the whole family in one picture. Read it as a family
tree drawn as boxes: at every level, a box splits into two siblings that sit
**next to each other**. Artificial intelligence splits into rule-based AI,
where people write the rules, and machine learning, which learns from
examples. Machine learning splits into classic machine learning, where
people still choose the features, and deep learning, which learns its own.
And deep learning splits by what a model *does*: predict or generate. LLMs
are one kind of generative model, the corner this course is about.

![The AI family: artificial intelligence splits into rule-based AI and machine learning; machine learning splits into classic machine learning and deep learning; deep learning splits into predictive and generative models, and LLMs are a kind of generative model](../figures/ai_family.svg "full")

*Figure 1. The AI family, with the siblings at every level and examples of each. This course is about the dark box: LLMs.*

<!-- speak: Figure 1 shows the AI family. Artificial intelligence splits into two siblings. On the left, rule-based AI, where people write the rules: QC thresholds, expert systems, chess computers and route planners. On the right, machine learning, which learns from examples. Machine learning splits again: classic machine learning, such as random forests, support vector machines, logistic regression, PCA and clustering, and deep learning, large neural networks that learn their own features. Deep learning splits into predictive models, such as image classifiers, cell-type annotation and peak picking in mass spectrometry, and generative models, such as image generators and protein design tools. Large language models, like ChatGPT, Claude and Gemini, sit inside the generative box. -->

The picture is a simplification, and it's worth knowing where. Predictive
and generative models also exist *outside* deep learning: a random forest
predicts, and simple statistical text generators existed long before neural
networks. Today, though, almost all useful generative AI is built with deep
learning, which is why it's drawn inside. There are also other ways to
slice the family, and you'll meet them in papers and news articles. One is
by *how* it learns: *supervised* learning from labelled examples, like our
"fine/problematic" samples; *unsupervised* learning, which finds structure
without labels, like PCA and clustering; and *reinforcement* learning, which
learns from feedback on its actions and is used to train chat assistants and
game-playing AI (*How did it learn?*). Another is by the kind of data: computer vision
(images, microscopy), natural language processing (text), speech, and
sequence models (DNA, proteins, spectra), application areas that cut across
all the boxes. And there's the old divide between *symbolic* AI (rules,
logic, expert systems) and *statistical* AI, everything that learns from
data. Most of today's AI is statistical; the rules approach lives on in QC
checklists and expert systems.

#### How we got here

The family didn't appear all at once; each branch grew out of the
disappointments of the one before. The first decades belonged to rules. In
the 1970s, researchers at Stanford built [MYCIN](https://en.wikipedia.org/wiki/Mycin), an expert system of about
600 if-then rules that helped identify the bacteria behind serious
infections, such as blood infections and meningitis, and suggested
antibiotics. In tests it did about as well as specialists, but it was never
used in hospitals: connecting it to hospital systems was impractical at the
time, and nobody could say who would be responsible if it was wrong. Expert
systems in general also ran into a wall: writing and maintaining all those
rules was slow, and the real world kept producing cases nobody had written
a rule for. Meanwhile, the idea of learning from examples was
already around. In 1958 the psychologist Frank Rosenblatt built the
[*perceptron*](https://en.wikipedia.org/wiki/Perceptron), a single artificial neuron that could learn to recognise
simple patterns. The New York Times reported the US Navy's expectation
that such machines would one day walk, talk, see, write and even be
conscious of their own existence. They didn't. Twice, in the 1970s and again in the late
1980s, the promises outran the results, funding dried up and the field went
through what are now called the [*AI winters*](https://en.wikipedia.org/wiki/AI_winter).

Learning slowly won anyway. In 1986 a short paper in *Nature* by David
Rumelhart, Geoffrey Hinton and Ronald Williams
([Rumelhart et al. 1986](https://doi.org/10.1038/323533a0)) showed how to train
networks with several layers (backpropagation, which comes back in *How did
it learn?*), and through the 1990s and 2000s classic machine learning, such
as support vector machines and random forests, became everyday tools,
including in biology. The real turning point came in 2012, when a deep
neural network called [AlexNet](https://en.wikipedia.org/wiki/AlexNet)
([Krizhevsky, Sutskever & Hinton 2012](https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html)),
trained on two ordinary graphics cards,
recognised objects in photos far better than anything before it. Three
things had come together: lots of digital data, cheap computing power from
the gaming industry, and better training methods. That started the
deep-learning boom, which led to the transformer in 2017, AlphaFold in
2020 and ChatGPT in 2022, all of which you'll meet in this chapter. Geoffrey
Hinton, one of the authors of both the 1986 paper and AlexNet, shared the
[2024 Nobel Prize in Physics](https://www.nobelprize.org/prizes/physics/2024/summary/) for this work.

<details class="think"><summary>Pause and think: is the cell-type annotation tool you use on single-cell data "AI"? Which box is it in?</summary>

Yes. Tools like CellTypist are machine learning (often classic classifiers
such as logistic regression, sometimes neural networks), and they are
*predictive*: they put a label on each cell. They're not generative and
they're not LLMs. Knowing that tells you how to judge them: like any
classifier, by their accuracy on labelled data, not by how convincing their
output sounds.

</details>

### Does it predict or create?

Look back at the lab question and you'll notice the answers came in two
kinds. Rules, machine learning and deep learning all gave us a *flag*: this
sample is unusual, that one isn't. The generative tools gave us something
new: code, test data, an explanation. That is the next useful distinction:
what a system *does* with your data. Most of the AI you may have met in analysis pipelines
predicts; the tools this course is about generate. That difference matters,
because checking a prediction and checking a piece of generated text are
quite different jobs.

| | Predictive AI | Generative AI |
|---|---|---|
| What it does | Puts a label or number on something | Creates new content |
| Lab example | "Is this cell a dendritic cell?" (classifier on flow data) | "Write a Python function that normalises this lipid table" |
| Output | A class, a score, a probability | Text, code, images, structures |
| Typical tools | scikit-learn, random forests, CellTypist | ChatGPT, Claude, Gemini, open models you run yourself |
| How you check it | Accuracy on labelled data | Read, run, test and verify every claim |

<!-- speak: The table compares the two flavours. Predictive AI puts a label or a number on something, for example deciding whether a cell is a dendritic cell from flow data; its output is a class, a score or a probability, and you check it by its accuracy on labelled data. Generative AI creates new content, for example writing a Python function that normalises a lipid table; its output is text, code, images or structures, and you check it by reading, running, testing and verifying every claim. -->

Both are "AI". This course is about the **generative** kind, and mostly
about **LLMs**. But plenty of AI in biology is not a chatbot at all:
cell-type annotation tools for single-cell data, deep-learning peak pickers
in mass spectrometry, image segmentation for microscopy. One example from
structural biology is worth a closer look, because it shows both how far AI
can go and how different "AI" can be from ChatGPT.

#### An example: predicting the shape of proteins

Start with the problem. A
protein is made as a long chain of amino acids, and within moments that
chain folds into a precise three-dimensional shape. The shape decides what
the protein does: which molecules it binds, where an antibody can grab it,
how a receptor on a dendritic cell recognises its ligand. The sequence is
easy to read from the DNA; the shape is not. Working it out
experimentally, with X-ray crystallography or cryo-electron microscopy, can
take a lab months or years per protein, and for many proteins it never
worked at all. Predicting the shape from the sequence alone, known as the
*protein folding problem*, had been an open challenge in biology for about
fifty years. Every two years, research groups test their methods on it in
a blind competition called [CASP](https://en.wikipedia.org/wiki/CASP).

In 2020, a deep-learning system from DeepMind (now Google DeepMind) called **AlphaFold**
(strictly speaking, its second version, AlphaFold 2) won that competition
by a wide margin. Given only the amino-acid sequence, it predicts where
every atom ends up when the chain folds, in minutes to hours, and for many
proteins its prediction is remarkably close to the experimental structure
([Jumper et al., *Nature* 2021](https://doi.org/10.1038/s41586-021-03819-2)).
Predicted structures for more than 200 million proteins are now freely
available in the AlphaFold Protein Structure Database, so if you've looked
up a protein on UniProt recently, you have probably seen one. Its
developers shared the [2024 Nobel Prize in Chemistry](https://www.nobelprize.org/prizes/chemistry/2024/summary/) for it.

Under the hood, AlphaFold uses the same key
building block as language models: **attention** (*What's inside?*), the
mechanism that lets each part of the input look at every other part. In
an LLM, attention links words in a sentence; in AlphaFold, it links amino
acids that may be far apart in the sequence but end up close together in
the folded protein. The big differences are in what it
learns from, what it produces and how broad it is. It is trained on
**protein sequences and known structures** from the Protein Data Bank, not
on text from the internet. Its output is **atom coordinates**, not words,
so you don't chat with it. And it is a **specialist**: superb at one
well-defined task, useless for anything else, whereas an LLM is a
generalist, decent at many things and expert at few.

Is AlphaFold predicting or generating? Both, depending on the version, which is why
it is a good reminder that the categories in this section overlap.
AlphaFold 2 (2020–2021) is best described as predictive: one sequence in,
one most likely structure out. AlphaFold 3 (2024) builds the structure with
a **diffusion model**, the same generative technique behind image
generators, and can also model proteins together with DNA, RNA and small
molecules
([Abramson et al., *Nature* 2024](https://doi.org/10.1038/s41586-024-07487-w)).

For us, two lessons carry over to everything else in
this course. First, AlphaFold reports how confident it is for every part
of the structure (a score called **pLDDT**), and low-confidence regions
should not be trusted; LLMs rarely tell you this, which is why we have to
check them ourselves. Second, a model trained on carefully curated
scientific data, for one narrow task, can be far more reliable than a
general chatbot answering the same kind of question from memory.

<details class="think"><summary>Pause and think: why does AlphaFold give you a confidence score per residue, while a chatbot rarely tells you how sure it is?</summary>

Because AlphaFold was trained on one narrow task with known right answers
(experimentally solved structures), so it could also learn to predict how
far off its own prediction is likely to be. A chatbot is trained to produce
plausible text about anything, and its wording doesn't reliably reflect
how sure it is: a shaky answer comes out in the same fluent sentences as a
solid one. (Researchers do find traces of uncertainty inside models, but
nothing you can rely on as a user.) That's why, with LLMs, the checking is
up to us.

</details>

AlphaFold isn't the only model built for biology. Language models trained
on protein sequences or on single cells, AI that helps annotate mass spectra,
and the sobering finding that some of them lose to a simple PCA are in
Module 10, [AI built for biology](../module_10_ai_built_for_biology/README.md).

> **In short**
> - AI is a family: rule-based AI and machine learning, and within machine learning, classic methods and deep learning.
> - Some AI *predicts* a label or a number; some *generates* new content. LLMs are the generative models for text.
> - AlphaFold is deep learning trained on protein structures: not an LLM, but it shares the attention idea.
> - ChatGPT, Claude, Gemini and Llama are all LLMs; the Extra reading page *Which tool for which job?* explains how they differ.

## 2. How does it work?

### How does it write?

Imagine you type a question into a chat window: *"Where do dendritic cells
migrate after they pick up an antigen?"* A second later an answer starts to
appear, word by word, as if someone on the other side is typing it. Nobody
is typing, of course, and there's no database being searched either. What
happens in between is simpler than you might expect, and once you've seen
it, many of the model's quirks start to make sense. So let's follow your
question on its way through the model. The first thing to know is that inside, a neural network is nothing but an
enormous amount of number crunching: multiplying and adding numbers,
billions of times over. It can't read letters, so your question first has
to be turned into numbers. That's the job of a **tokeniser**, a
small program that chops text into frequent chunks called **tokens**. It
uses a fixed vocabulary that was learned from lots of text; Llama 3, for
example, knows about 128,000 different tokens. Common words like "cells" or
"the" are a single token. Rarer words are cut into pieces: "dendritic"
becomes three. And the names we use every day in the lab, such as lipid
names and gene IDs, fall apart into many small fragments, sometimes almost
one per character. The figure shows how GPT-4's tokeniser actually cuts up
a sentence, a lipid name and a gene ID. (The lipid is written in the older
`d18:1` shorthand you still see in many papers; today's LIPID MAPS notation
is `Cer 18:1;O2/16:0`, which falls apart just as badly.)

![How text becomes tokens: a sentence of 7 words becomes 10 tokens, the lipid name Cer d18:1/16:0 becomes 10 tokens, and a gene ID becomes 6 tokens, each with an ID number](../figures/tokens.svg "full")

*Figure 2. Text becomes tokens, as cut by GPT-4's tokeniser (2023). Other and newer models cut slightly differently, so the exact counts vary, but the pattern is the same: everyday words are cheap, scientific names are expensive.*

<!-- speak: Figure 2 shows how text is cut into tokens, using GPT-4's tokeniser. The sentence "Dendritic cells migrate to the lymph node", seven words, becomes ten tokens: the word dendritic alone is cut into three pieces. The lipid name Cer d18:1/16:0 becomes ten tokens, almost one per character. A gene ID becomes six tokens. Each token has an ID number in the vocabulary. -->

Why chunks, and not simply letters or whole words? It's a compromise.
Working letter by letter would make every text very long, and the model
would have to spend a lot of effort just to recognise words. A vocabulary of
whole words would need millions of entries and would still be stuck the
moment it met a word it had never seen, like a new gene name. Chunks sit in
between, and the vocabulary is simply the list of all the different chunks
the model knows, each with its own ID number, a bit like a dictionary. It helps to see that building this vocabulary and training the model are
two separate steps. The vocabulary comes first, and it involves no learning
in the neural-network sense, only counting. You start from single
characters and look through a huge pile of text for the pair that occurs
together most often. That pair becomes a new chunk: "t" and "h" become
"th". Then you count again: "th" and "e" become "the". You keep merging the
most frequent pairs until the list has the size the developers want, for
example 128,000 chunks. Everyday words end up as one chunk, because they
are common; anything rare can still be written, just with more, smaller
pieces. Spaces and punctuation are part of the chunks too, which is why a
word often has a different token with a capital letter or a space in front
of it.

So who decides what a chunk is? Nobody picks them one by one. The
developers choose the recipe: which text to count in, and how big the list
should be. The counting then decides the chunks by itself. That's why every
company's models cut text slightly differently: each built its own list
from its own pile of text. Once the list is fixed, it never changes. The
counting recipe has a name, [*byte-pair encoding*](https://en.wikipedia.org/wiki/Byte_pair_encoding), and a nice origin: it was
invented in 1994 as a way to compress computer files, and borrowed for
language models around 2016, when researchers needed a way to translate
words a system had never seen before. Only then does training
begin, and *that* is where the model learns how tokens relate to each
other: which ones tend to follow which, and in what context. That learning
happens through backpropagation, as you'll see in *How did it learn?*. The
vocabulary is the alphabet; training is learning the language. This way of cutting explains some of the strange things you may have seen.
Because a model sees chunks rather than letters, it is surprisingly bad at
tasks about letters, such as counting how many r's are in "strawberry" or
reversing a word: it never sees the separate letters, only a few
chunks (GPT-4 cuts "strawberry" into "str", "aw" and "berry"). Calculations go wrong for a related reason, and that may sound strange at
first. If the model is one big calculating machine on the inside, why can't
it do a simple sum? Because those internal calculations are not about your
numbers. They are the machinery the model uses to predict text, a bit like
the electrical signals in your own neurons: your brain runs on them all
day, but that doesn't make you good at measuring voltages. To the model, a
sum you type in is just more text. When you ask it "what is 2047 times
381?", it doesn't multiply anything. It sees a few number chunks (GPT-4
cuts 2047 into "204" and "7") and then does what it always does: write
the most likely next token. For sums it has seen thousands of times in its
training text, like 2 + 2 or 12 × 12, the most likely answer is also the
right one. For a sum it has never seen, it writes digits that *look* like a
plausible answer, of roughly the right length and starting with roughly the
right numbers, but the digits are a guess, not a calculation. That's why
you should never trust a mean, a fold change or a p-value that a model
worked out "in its head". Ask it to write code that does the calculation
instead, and run that code yourself; many chat apps now do this
automatically behind the scenes. And because the vocabulary was built
mostly from English text, other languages, Dutch included, are usually cut
into more tokens for the same message, which makes them a little slower
and more expensive to process. In GPT-4's tokeniser, "Dendritic cells
migrate to the lymph node." is 10 tokens, while the Dutch "Dendritische
cellen migreren naar de lymfeklier." is 16: "lymfeklier" alone falls apart
into five pieces.

That sounds like a technical detail, but tokens are the unit everything in
a language model is counted in, so they turn up in daily use more than
you'd think. As a rule of thumb, **one token is about ¾ of an English
word**: 100 tokens is roughly 75 words, and a 750-word abstract is about
1,000 tokens. Scientific text costs more, as the figure shows. Cloud models
**charge per token**, every model has a **maximum number of tokens** it can
take in at once (its context window, which Module 4 looks at more closely),
and **speed** is measured in tokens per second. Here's where it bites: paste
a lipidomics table of 300 species and 24 samples into a chat, and you're at
tens of thousands of tokens before you've even asked your question. That's
expensive and slow, and usually unnecessary, because the model rarely needs
your numbers to help you write the code that processes them.

Back to your question. Each of its tokens has an ID number, and each ID is
looked up in a big table that turns it into a long list of numbers, a few
thousand values, called an **embedding**. You can think of an embedding as
coordinates on a map of meaning, where words and phrases that mean similar
things end up close together. If you've ever made a PCA plot of samples,
you know the idea: each sample becomes a point, and similar samples
cluster. Embeddings do the same for language, only in thousands of
dimensions instead of two, so "dendritic cell migration" and "DC
trafficking to lymph nodes" land close together even though they share few
words. From here on, the model works only with these numbers. The same
trick also lets a search find passages by meaning rather than by exact
keywords, which comes back in *Why does it make things up?* and in the
Track B project.

Now the model can start writing. Using a trained model like this is called
**inference**, as opposed to training, and it happens every time you press
Enter. The app first puts everything together into one long text: its own
instructions, the conversation so far, any files you attached, and your new
question. The model reads all of those tokens in one go. Then it does one
thing, and only one thing: it gives every token in its vocabulary a
probability of coming next. One token is picked, added to the end of the
text, and the whole text, now one token longer, goes through the model
again to find the next one. And again, and again. The figure shows a single
step of this loop, a few words into an answer.

![Tokens go into the model, which scores every possible next token; the most likely one, lymph, is picked, appended and the loop repeats](../figures/next_token_loop.svg)

*Figure 3. Generation is a loop: score every possible next token, pick one, append it, repeat.*

<!-- speak: Figure 3 shows how the model writes. All the tokens so far, here: dendritic cells migrate to the, go into the model. The model gives every possible next token a probability; lymph gets 0.71, draining 0.12, and so on. One token is picked, lymph, it is added to the text, and the loop starts again, until the model produces an end token. -->

That loop is all there is. The answer you get is not looked up, and it
isn't written out in advance either: it is built one token at a time, each one
chosen because it seemed the most fitting continuation of everything
before it, until the model produces a special "end" token. That's why
answers appear word by word on your screen, and why writing an answer takes
longer than reading your question: the input can be read all at once, but
the output has to be made step by step. It also explains a lot of what
comes later in this chapter. A model that always writes the most fitting
next token will write fluent, confident text, whether or not it actually
knows the answer. The idea itself is surprisingly old. In 1948
([Shannon, *A Mathematical Theory of Communication*](https://en.wikipedia.org/wiki/A_Mathematical_Theory_of_Communication)),
long before computers could
do anything like this, the mathematician Claude Shannon, the founder of
information theory, generated "English" by picking each next word based on
the word before it. He did it by hand with an ordinary book: open it at a
random page, find the current word, and take whichever word followed it. The result read like
English and meant nothing. Seventy years later the recipe is the same in
spirit, write the next piece based on what came before; what changed is the
scale: instead of one previous word, today's models look at many thousands
of tokens, and instead of counts from one book, they learned from a large
part of everything ever written.

There is usually more than one good next token, and the app picks among
them with a little randomness. That's why asking the same question twice
can give you one answer that starts "Dendritic cells travel to the nearest
lymph node…" and another that starts "After picking up an antigen, DCs
mature and…": both fine, worded differently. Module 4 follows the loop more
closely: how exactly the next token is picked, how you can make answers
more consistent, and why the model has no memory of you. Here, the obvious next question is
where all those probabilities come from in the first place. The answer is
training.

### How did it learn?

A model gets those probabilities from two rounds of training. The first,
*pretraining*, feeds it an enormous amount of text and teaches it one thing:
predict the next token. What comes out is a *base model*, which knows a
great deal but simply continues whatever text you give it. The second,
*post-training*, turns that base model into the helpful assistant you chat
with, one that follows instructions and answers questions. You could say
the first round gives it its knowledge and the second its manners. We only
ever use the finished result, but both rounds leave their marks on how it
behaves, so let's look at each in turn.

#### Step 1: pretraining (learning to predict the next token)

The model starts as a huge network with random parameters. It is then fed
an enormous amount of text: web pages, books, Wikipedia, code, scientific
articles; for current models, trillions of tokens. That text was collected
up to a certain date, the **training cutoff**: the model knows nothing that
happened after it, unless you tell it or give it a search tool. The training
task is always the same:

> Given all the tokens so far, predict the next one.

For every position in every text, the model guesses a probability for
every possible next token. The guess is compared with the token that
actually came next, and an algorithm
(backpropagation with gradient descent, published in 1986 by Rumelhart,
Hinton and Williams in *Nature*: [the original paper](https://doi.org/10.1038/323533a0);
[an overview on Wikipedia](https://en.wikipedia.org/wiki/Backpropagation))
nudges all parameters a tiny bit so that the right token would
have been slightly more likely. Repeat this billions of times, on
thousands of specialised chips, for weeks to months. That sounds trivial, but to predict the next word well across all of
human text, the model has to pick up grammar, facts, styles, the structure
of code, the logic of arguments, and the vocabulary of every field
including immunology. It also absorbs culture, language and the time its
texts were written in: what was common knowledge, and common opinion, in
the sources it read. Nobody programs these in; they emerge because they
help prediction. What comes out is a **base model**: a superb text continuer, not an
assistant. Ask a base model a question and it may answer, or it may
continue with three more questions, because that is also plausible text.

#### Step 2: post-training (making it an assistant)

To get a helpful chat assistant, the base model is trained further, in two
ways. First comes **instruction tuning** (also called supervised
fine-tuning): training on many examples of good conversations, a request
followed by a helpful answer, so the model learns the "assistant" format and
behaviour. Then comes **preference training**: people, and increasingly
other AI models following written principles, compare pairs of answers and
say which is better: more helpful, more honest, safer. The model is then
trained toward the preferred kind of answer. The best-known version is
called **RLHF** (reinforcement learning from human feedback), described for
ChatGPT's predecessor by
[Ouyang et al. (2022)](https://arxiv.org/abs/2203.02155); training with AI
feedback guided by written principles is known as Constitutional AI
([Bai et al. 2022](https://arxiv.org/abs/2212.08073)). Some models are
additionally trained to **reason**: to write out a long internal chain of
thought before answering, which helps on maths, code and multi-step
problems. These are often called **reasoning models**. (Whether the
reasoning they show is what really drove the answer is a separate question;
see Module 3, [Inside the model](../module_03_inside_the_model/README.md).) The same idea of training an existing model a bit further on your own
examples is called **fine-tuning**. It's possible for open-weight models,
but rarely needed for our kind of work: a good prompt, or giving the model
the right documents, usually gets you most of the way.

This step shapes the personality you meet: polite, eager to help,
structured answers, refusing some requests. It also explains a known side
effect: models are trained toward answers people *like*, which can tip
into agreeing with you too easily. Push back on an answer and many models
fold, even when they were right. Researchers call this **sycophancy**
([Sharma et al. 2023](https://arxiv.org/abs/2310.13548)). Post-training is also the step that turned language models into
household names. OpenAI's [GPT-3](https://en.wikipedia.org/wiki/GPT-3), released in 2020, was already very
knowledgeable, but it was a base model, used mostly by developers who knew
how to coax it with carefully written text. On 30 November 2022, OpenAI put
a post-trained version into a simple chat window and called it
[ChatGPT](https://en.wikipedia.org/wiki/ChatGPT).
Within about two months it had an estimated 100 million users, at that time
the fastest-growing consumer app ever. The underlying technology had
existed for a while; what changed was that it now followed instructions
and anyone could talk to it.

#### Where its knowledge ends up

All that training leaves the model with one thing: a very large set of
numbers, its parameters. And that has an important consequence: **knowledge is not stored as a database of
facts.** It is smeared across billions of numbers as statistical
associations. Frequently seen facts are represented robustly; rare ones
(that one lipid species, a 2023 paper with 12 citations) only weakly, and
the model doesn't reliably tell you which is which. Keep in mind that
this is about how *often* something was said, not whether it is *true*. If
many websites, papers or blogs repeat a wrong fact, the model will hold it
more firmly than a true one that was mentioned only a few times. Keep that
in mind, because it explains the most important failure of these models.

### Why does it make things up?

Remember the colleague from the start of this chapter, whose three
references for a lipid transporter turned out not to exist? We now have
everything we need to explain what happened. A model writes one plausible
token after another, from patterns it learned during training, and it only looks things up when the app gives it a tool.
So what happens when you ask about something
it saw only rarely during training, or never? It does the only thing it
can: it keeps producing plausible text. The result is called a
**hallucination**: a fluent, confident answer that is simply not true, like
a reference that doesn't exist, a gene in the wrong pathway, or a made-up
p-value. It isn't lying, and it isn't a bug that will be fixed next year. It
follows directly from how the models work. The model is trained to produce
**plausible** continuations, not to check facts. Its knowledge is a
statistical smear, strong for common facts and weak for rare ones, and
nothing in the text it writes tells you "this one is shaky". References are a special risk:
they have a very predictable *shape* (authors, year, journal, DOI), so the
model can produce a perfectly shaped reference whose content was never
real. When this was measured for ChatGPT, a large share of its references
turned out to be fabricated or wrong
([Walters & Wilder 2023](https://doi.org/10.1038/s41598-023-41032-5)). And
post-training rewarded helpful, confident answers, so "I don't know"
doesn't come naturally unless it was specifically trained.

What helps is giving the model the evidence instead of asking it to
remember. Paste the source text (Module 4), or let it look things up with a
tool (Module 8). The general version of this is called **RAG**
(retrieval-augmented generation): first *find* the relevant passages in
documents you trust, using embeddings, then let the model answer only from
those, with references to where it found them. Module 4 looks at how that
works and how much it helps. For a thorough
overview of why models hallucinate and what helps, see the survey by
[Ji et al. (2023)](https://doi.org/10.1145/3571730).

> **Tip:** the more specific and checkable a claim is (a DOI, a number, a
> gene ID), the more you should check it. For a key fact you can't check
> straight away, there's a quick test: ask the same question again in a
> fresh chat. If the two answers disagree, trust neither.

<details class="think"><summary>Pause and think: a model gives you a confident answer about a lipid species you've never heard of. Based on how it works, why should that make you more careful, not less?</summary>

Because the confidence comes from the *language*, not from knowledge. The
model writes every answer in the same fluent tone, whether the topic
appeared millions of times in its training data or twice. A rare lipid
species is exactly where it has the vaguest impression and the greatest
chance of filling the gap with something plausible. The rarer the topic,
the more you should check.

</details>

Researchers have since looked inside a model to see what happens when it
makes something up. It seems to have a default "I can't answer that", which
a feeling of "I know this" switches off; hallucinations happen when that
switch fires for a name that is only half familiar. More in
Module 3, [Inside the model](../module_03_inside_the_model/README.md).

### What's inside? (optional)

This section goes one level deeper. You don't need it to use AI well, so
feel free to skip ahead to *What is it good and bad at?* But if you've ever wondered what is actually
inside these models, and why AI changed so quickly after 2017, here it is. Almost all current LLMs use the **transformer** architecture. It comes
from one short paper that is worth knowing a little about, because it
explains why AI changed so quickly after 2017. That year, eight researchers
at Google, with Ashish Vaswani as first author, published a paper with the
cheeky title
[*Attention Is All You Need*](https://arxiv.org/abs/1706.03762)
(Vaswani et al., NeurIPS 2017). They were working on machine translation,
English to German and English to French, not on chatbots.

Until then, the best language models read
text the way we do: one word at a time, left to right, carrying a running
summary along (so-called recurrent neural networks, such as LSTMs;
[Hochreiter & Schmidhuber 1997](https://doi.org/10.1162/neco.1997.9.8.1735)). That
had two big drawbacks. Training was slow, because each word had to wait for
the previous one, so you couldn't make good use of modern graphics chips
that do thousands of calculations at once. And information from far back in
a long text tended to fade from that running summary. Their idea was to drop the word-by-word reading entirely and rely only on
**attention**: let every word look directly at every other word in the
text and decide which ones matter for understanding it. In the sentence
*"The receptor on the dendritic cell was upregulated because it was
activated by LPS"*, attention is what lets "it" connect strongly to "cell"
or "receptor" rather than to "LPS". Three ingredients made this work. With **self-attention**, every token
computes how relevant every other token is to it and gathers information
accordingly, all in one step. With **multi-head attention**, this is done
several times in parallel, so different "heads" can track different kinds
of relationships at once: grammar, meaning, which word refers to which. And
**positional encoding** gives the model extra information about each
word's position, because all words are processed at the same time; that
way "LPS activates DCs" and "DCs activate LPS" are not the same thing.

Why did it matter so much? Because everything happens in parallel,
transformers can be trained on far more text, on far more chips, than the
older models. That made it possible to simply scale up: bigger models, more
data, better results
([Kaplan et al. 2020](https://arxiv.org/abs/2001.08361) measured how
reliably this scaling pays off). Within a few years the design was
everywhere: Google's [BERT](https://arxiv.org/abs/1810.04805) (2018) for
understanding text, OpenAI's **GPT** series for
generating it (the "T" in GPT stands for *Transformer*), and eventually
ChatGPT (2022), Claude, Gemini and Llama. The same attention idea also sits
inside AlphaFold 2, applied to amino acids instead of words
([Jumper et al. 2021](https://doi.org/10.1038/s41586-021-03819-2)). The 2017 paper has
become one of the most cited scientific papers of the past decade. It's a short and readable paper (it's on the References page); sections 1 to 3
are enough to get the idea.

#### How a transformer is built

In broad strokes, the model is a stack of identical **layers**; an
8-billion-parameter model like Llama 3.1 8B has 32 of them. In every layer,
an **attention** step lets each token look back at all earlier tokens and
pull in information from the relevant ones. That is how "it" in a sentence
gets linked to the right noun, or how a gene name in your question gets
linked to the context you gave 2,000 tokens earlier. A second step in each
layer, a feed-forward network, transforms that information. After the last
layer, the model outputs a probability for every token in its vocabulary:
the prediction for what comes next. Much of what the model "knows" is
stored in these weights: not in one place, but spread across all those
layers. That is where the knowledge from *How did it learn?* lives.

Can you look inside and see what those layers are doing? Researchers have
started to, with techniques borrowed in spirit from biology: find the
parts, then switch them on and off. What they found, from a model that
plans its rhymes ahead to the switch that seems to misfire when it
hallucinates, is in Module 3,
[Inside the model](../module_03_inside_the_model/README.md).

### What is it good and bad at?

Think back to the lunchtime stories once more. The brilliant summary and
the invented references came from the very same mechanism, and everything
so far points the same way. A model that writes the most
plausible next token, from patterns in an enormous amount of text, is
excellent at anything that is mostly about language and structure:
explaining a concept at whatever level you ask for, writing and debugging
code, rewriting, summarising and translating text, turning messy notes into
a tidy table, and brainstorming. It also handles sequence-like text well,
such as FASTA, SMILES or lipid shorthand. The same mechanism explains where
it trips. It predicts digits as text, so it is weak at exact calculations and
statistics: never trust a fold change or p-value it worked out in its head,
but let it write code and run that. It is shaky on facts it rarely saw
during training, such as niche lipids or recent papers, and it knows
nothing after its training cutoff. It produces references that look right
whether or not they exist. And it rarely says "I don't know" unless you
ask it to. Module 2 turns this into practical advice for everyday work,
starting with the question that comes before all the others: what you may
show it in the first place.

#### Seven myths, quickly busted

These come up in almost every conversation about AI, including at the coffee
machine. Each one is understandable, and each one can lead you to trust a
tool more (or less) than you should.

1. **"It looks things up."** Only if the app gives it a search tool.
   Otherwise it answers from what it learned during training.
2. **"It learns from our conversation."** Not in the sense of updating the
   model. Within one chat it "remembers" because the whole conversation is
   resent each time (Module 4). Some apps also save notes about you (a memory
   feature), and some providers may use chats to train *future* models,
   depending on your settings.
3. **"It understands like a person."** It is extremely good at language
   patterns. Whether that counts as understanding is a fun debate for the
   borrel, but in practice: treat it as a brilliant, overconfident intern.
   We are also easily fooled here, and have been for a long time. In 1966
   Joseph Weizenbaum at MIT wrote [ELIZA](https://en.wikipedia.org/wiki/ELIZA), a tiny program that played a
   therapist by turning your sentences back into questions ("I feel
   tired." "Why do you feel tired?"). It understood nothing, yet people
   confided in it, and Weizenbaum's own secretary asked him to leave the
   room while she talked to it. Fluent language makes us assume a mind
   behind it.
4. **"Turning off training in settings makes it private."** Your data still
   travels to the company's servers. Only a model that runs on your own
   computer keeps it there (Module 2 follows the data).
5. **"Bigger is always better."** For simple tasks (reformatting,
   extracting), a small model is often good enough, and a small one can
   even run on your own computer, so the data stays at home.
6. **"It reads everything you give it."** A big context window means the
   model can *take in* thirty papers, not that it reads them all equally
   well. Models pick up what's at the start and the end of a long input
   best and miss more in the middle, and in a 2025 test of eighteen
   models, performance dropped as the input grew, even on very simple
   tasks ([Chroma 2025](https://research.trychroma.com/context-rot)). Give
   it less and more focused material: one paper at a time works better
   than all of them at once (Module 5, part 2).
7. **"The longer the chat, the better it knows me."** It's the other way
   round. A long chat fills up with old attempts, dropped ideas and
   corrections, and all of that keeps steering the answers; at some point
   the app also starts summarising quietly, and details from the start get
   lost. For a new topic, start a new chat with a three-line summary, and
   keep what it should always know in standing instructions (Module 7).

> **In short**
> - Text is cut into tokens, and the model writes one token at a time, picking each from a probability distribution.
> - Pretraining gives it knowledge up to a cutoff date; post-training makes it a helpful, sometimes too agreeable, assistant.
> - Knowledge is stored as frequency-based associations, not checked facts. That's why it makes things up, and why giving it the evidence helps most.
> - Great at language, code and structure; weak at exact calculations, rare facts, references and knowing when it doesn't know.

---

## 3. Summary and what's next

### Chapter summary

We began with three lunchtime stories: a brilliant summary, three
references that didn't exist, and a table that maybe shouldn't have been
pasted. This chapter explained why a model can do the first and the second.
The third, where your data goes, is the subject of Module 2.

AI turned out to be a family. Rules, machine learning and deep learning
describe how a system learns, each with its own examples; predicting and
generating describe what it does, and LLMs are the generative models for
language. AlphaFold showed how different "AI" can be from a chatbot, and how
useful an honest confidence score is. An LLM is made in two big steps:
pretraining, where it learns to predict the next token on an enormous amount
of text up to a cutoff date, and post-training, where it learns to be a
helpful assistant. Inside sits a transformer, the architecture from the 2017
"Attention Is All You Need" paper, and its knowledge ends up as
frequency-based associations rather than checked facts.

Everything else follows from that. The model writes one plausible token at
a time, which explains both its talents (fluent language, code, structure)
and its weak spots (calculations, rare facts, invented references, and
rarely saying "I don't know"). The brilliant summary and the invented
references are the same mechanism at work, once on a text the model could
read and once on facts it had to remember. That is why the habit this
course keeps coming back to is checking: give the model the evidence where
you can, and verify anything specific where you can't.

**Key points**

- AI is a family; LLMs are generative deep-learning models for language.
- An LLM predicts plausible text, one token at a time; it only looks things up when the app gives it a tool.
- Its knowledge stops at a training cutoff and reflects how often something was said, not whether it is true.
- Fluent and confident is not the same as correct: numbers, references and rare facts are where to check first.
- Verification is your job, and it is easiest when you give the model the source instead of asking it to remember.


### Looking ahead

You now know what a model is, how it writes and why it makes things up.
Module 2 picks up the third lunchtime story: where your data goes when you
press Enter, which data may go where, which tool to choose, and what the
watermarks and the big debates are about. After that, Module 4 is about how
you *ask*: it follows your prompt through the model, from temperature to
the context window, and treats prompt engineering as a real skill. Prefer a
quick recap first? There are [slides for this module](slides.md).


---

## Try it: catch a model guessing

![Guess the next word. A slot machine rolls past moon, beach, gym and pub, and stops at lymph.](../figures/scenes/next-word.svg)

This chapter made three predictions about how a language model behaves: it
can't see letters, it writes digits instead of calculating them, and it
produces references by shape. If you feel like seeing that for yourself,
here is a way to play with it. It takes about 15 minutes in whatever chat
assistant you may use for work, nothing has to be installed, and the
chapter is complete without it. Use public topics only, and it helps to
guess what will happen *before* each step: a prediction you made in advance
teaches you more than an answer you read afterwards.

1. Ask: "How many times does the letter r occur in
   'dendritic reticular cell'? Answer straight away, without writing it
   out." Count for yourself (three). Then ask the same question again and
   tell it to spell the phrase out letter by letter first. Does that change
   the answer, and can you say why from what you know about tokens?
2. Ask: "What is 2047 times 381? Answer from memory, without
   using code or a calculator." Check with a calculator (779,907). Then
   start a fresh chat and ask the same sum with no restrictions. Many apps
   now quietly write and run a line of code; if yours shows that it did,
   that is the lesson in action: the model didn't get better at sums, it
   was given a tool.
3. Ask one factual question from your own field in two fresh
   chats, something specific enough to have a checkable answer. Compare the
   two answers. Where they differ, which one is right, and how would you
   find out?
4. With web search switched off, if your app lets you, ask
   for three papers on a niche public topic, such as ceramide synthases in
   dendritic cells, with authors, year, journal and DOI. Open each DOI at
   `https://doi.org/`. Does the paper exist, and is it the paper the model
   said it was?

Afterwards, a few questions are worth a thought, ideally with a colleague. Which of your
predictions were wrong, and what does that tell you about your own picture
of these tools? If the model got the sum or the references right, was that
because it knew, or because the app gave it a tool, and how could you tell?
And which of these four checks would you actually repeat in daily work?

**On paper.** No chat assistant at hand, or not sure yet which one you may
use? It works as a thought experiment too. For each of these eight requests,
ask yourself whether you'd expect a model to do it well from memory, and how
you would check the result: explain what a Western blot loading control is for;
give the molecular weight of murine CCR7 to one decimal; rewrite a methods
paragraph in the past tense; list five 2026 papers on lipid droplets in
dendritic cells; calculate the mean of twenty numbers; turn messy notes
into a table; say how many letters are in "sphingomyelin"; translate an
abstract into Dutch. It's fun to compare your answers with a colleague's,
and with the table of strengths and weaknesses in *What is it good and
bad at?*

If you tried it, you will probably have seen at least one answer that was
fluent, confident and wrong (or one where a tool saved it), and you can now
explain it from how the model works.

**Going further (optional).** Curious how a much smaller model does on the
same four steps, running on your own laptop? Nobody is expected to install
anything for this course, but the Extra reading page
[Local models, one step further](../course/local_models_further.md)
shows how.

---

**Next:** [Module 2 – Using AI safely](../module_02_using_ai_safely/README.md)

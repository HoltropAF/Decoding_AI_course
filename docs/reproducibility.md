# Reproduce the course build

The offline dashboard is built with the Python standard library. The reference
check used Python **3.14.7** and Microsoft Edge **158.0.4370.33** on Windows.
Participants only need the dashboard and a browser.

From the repository root, rebuild the file and check it:

```bash
python course/build_dashboard.py
python course/build_dashboard.py --check
```

The check compares the generated and tracked bytes and exits nonzero if the
dashboard is stale. The SHA-256 shown in the dashboard identifies the builder,
template, bundled Markdown renderer and effective course inputs. Git identifies
the checkout used for a published build. See the [source pin workflow](../CONTRIBUTING.md#under-the-hood).

## Export the slides

Use [Marp CLI 4.5.1](https://github.com/marp-team/marp-cli/releases/tag/v4.5.1).
On Windows, the standalone release can export with Edge. The commands below
assume `marp` is on your path. Run them from the repository root.

```bash
marp --browser edge --allow-local-files --pdf module_01_foundations/slides.md
marp --browser edge --allow-local-files --pptx module_01_foundations/slides.md
```

Allow local files only for slide sources you trust. The exact export layout
can vary with the browser and installed fonts.

## Run the optional local model example

Nothing in the course requires a local model. The how-to for those who
want to try one is on the Extra reading page
[Local models, one step further](../course/local_models_further.md); this
section records what the two optional scripts were tested with.

The smoke check used Python **3.14.7**, **requests 2.34.2** and
**Ollama 0.40.16** with its local HTTP API. The tested model was
`llama3.1:8b` (GGUF, Q4_K_M), manifest SHA-256
`46e0c10c039e019119339687c3c1757cc81b9da49709a3b3924863ba87ca666e`.

```bash
python -m pip install requests==2.34.2
ollama pull llama3.1:8b
python course/local_models/test_ollama_local.py --prompt "Reply with the word hello, then stop."
```

For the smoke check, expect a short greeting and a successful exit. Exact
output text and timing can vary.

The second script, `course/local_models/extract_deg_pathways.py`, also
needs **pydantic** (version 2; its `--dry-run` was re-checked with
pydantic 2.13.5 in December 2026) and reads its prompt template from
`course/local_models/structured_bio_prompt.json` in the same folder. A dry
run prints the assembled prompt without contacting any model:

```bash
python -m pip install requests==2.34.2 pydantic
python course/local_models/extract_deg_pathways.py --dry-run
```

Two settings decide whether a run is what you think it is, so record them
with the model tag. The first is the context window. Ollama's default
depends on the graphics memory it finds (4,096 tokens below 24 GiB, as of
December 2026), and longer prompts lose their beginning without an error.
The smoke check's prompt is far below that; `extract_deg_pathways.py` sets
`num_ctx` itself (8,192 by default, `--num-ctx` to change it). The second
is where the model runs. Ollama also serves cloud models through the same
local address; they carry `cloud` in their tag and send the prompt to
ollama.com. The reference runs used a model that is stored locally, and
the digest check below only makes sense for such a model.

The optional SDK contract check used **ollama 0.6.3**. To run the tests
against both clients, install the two pinned packages and use the same
test entry point. These tests start a local fixture server and require
no model or running Ollama service.

```bash
python -m pip install requests==2.34.2 ollama==0.6.3
python -m unittest discover -s course/tests
```

The model tag can move. To verify the reference model, open
`http://127.0.0.1:11434/api/tags` locally and compare the full `digest` for
`llama3.1:8b`. [Ollama model-list API](https://docs.ollama.com/api/tags)

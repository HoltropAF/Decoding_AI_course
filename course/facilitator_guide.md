# Facilitator Guide

For whoever runs a group session. Anyone who has read the module can
facilitate it; you do not need to be an AI expert, only to have read the
chapter and gone through its *Try it* and self-check yourself the week
before, so you know what you will show.

A session is a conversation about the chapter. Everyone can read the
chapter at home; what a group adds is the comparison of what people
noticed and the argument about what it means. Some people will have tried
things at home and some won't, and the session works either way: whatever
the group tries, it tries together, in the room. So the plan below gives
most of its time to trying it in pairs and to the critical questions, and
none of it to installing software or to checking who did what: the course
needs a browser and a chat assistant, nothing else.

---

## Standard 2-hour session

| Time | Block | Notes |
|------|-------|-------|
| 0:00 | Recap & check-in (10 min) | What stayed with people from the chapter? Did anyone run into something since last time, a surprise or a failure? Nobody has to have tried anything |
| 0:10 | Slides (25 min) | `module_XX/slides.md` as a shared recap; speaker notes contain the talking points |
| 0:35 | Worked example (15 min) | Go through the module's *Try it* yourself, on screen, in a chat assistant, including at least one failure. Ask the room to predict the answer first |
| 0:50 | Try it in pairs (25 min) | The *Try it* (10–20 min), together, here in the room; it needs no preparation. Pairs who like to measure things can go on to the mini-experiment. Chat assistant or paper; nothing to install |
| 1:15 | Side by side (10 min) | What did the pairs see? Put it next to each other, with any experiment numbers in a shared table. Where do pairs disagree? |
| 1:25 | Critical questions (30 min) | Two or three questions from the self-check, discussed properly. This is the heart of the session |
| 1:55 | Close (5 min) | Confidence re-rating in the dashboard; next session date and what to read |

The two hours assume that everyone has read the chapter beforehand (30 to
70 minutes, depending on the module; the chapter's opening box gives its
time). Say so in the invitation; the reading is the only thing a session
asks for. Self-paced learners read the chapter, and can then try things
and do the self-check if they like; the slides are an optional recap. In
a group session the slides work well as the shared summary.

If time runs short, cut the slides, not the discussion.

## Preparation checklist (one week before)

- [ ] Read the chapter and go through its *Try it* yourself, in the chat
      assistant you will show on screen; run the mini-experiment too if
      you plan to offer it
- [ ] Check that the links in the module still work and that the facts in
      its *AI-researched* boxes are still right (models and policies change
      quickly; update the module if needed)
- [ ] If you offer the mini-experiment, prepare a shared table for it
      (whiteboard or spreadsheet)
- [ ] Tell participants what to read, and to bring a laptop or tablet with
      a chat assistant their work account allows. Nothing to install, and
      nothing to prepare beyond the reading
- [ ] Choose which two or three critical questions to discuss, and think of
      one example from the lab's own work for each
- [ ] If you'd like the slides as a file, export them:
      `npx @marp-team/marp-cli@4.5.1 --allow-local-files module_XX/slides.md --pptx`
      (or `--pdf`), run from the repository root. Showing them from the
      dashboard works just as well

## Per-module notes

Each module's *Try it* ends with an optional "Going further" for people
who want to try the same thing with a terminal, a coding tool or a model
on their own laptop. Leave that for after the session, or for a separate
evening with the people who are interested. Don't spend group time on
installs.

### Orientation (`course/slides_00_orientation.md`, 30 min)

Can be combined with the first Module 1 session in a single 2.5-hour
meeting. Ask everyone to check their AI account privacy settings before
Module 1.

### Module 1 – Foundations

- **Worked example that lands:** ask a chat assistant, without search, for
  five references on a public topic, then look each one up live.
- **Pitfall:** the discussion drifts into "which model is best". Steer back
  to "how would we measure that?"
- **Experiment pooling:** if pairs counted citations, combine the counts
  into one table; the pooled n makes the point about small samples
  concrete.

### Module 2 – Using AI safely

- **What gets people talking:** classifying example data into the four
  classes, in pairs. The value is in the cases where pairs disagree.
- **Discussion:** what would people no longer paste? Anyone who has looked
  at their own account settings can say what they found; looking them up
  together, on the spot, works too.
- **Pitfall:** treating the four classes as official policy. They are
  sensible defaults; the data steward has the last word.
- **Optional demo:** if you happen to have a local model on your own
  laptop, switching off Wi-Fi and showing that it still answers takes one
  minute and makes "cloud versus local" stick. Nobody else needs to install
  it.

### Module 3 – Prompting & Context

- **Worked example:** the same question about the made-up gene list as a
  bare prompt and as a full briefing, in two fresh chats, side by side.
- **Discussion starter:** change the context to "hepatocytes, fasting" and
  compare the pathways. What changed, and should it have?
- **Experiment pooling:** if the group likes to measure, let pairs take one
  condition each and repeat it a few times, then pool. Disagreement between runs is the result, not a
  nuisance.
- **Pitfall:** hunting for a magic phrase. Steer back to "what did the
  model not know, and how would we test this prompt?"

### Module 4 – Making it reliable

- **Worked example:** the sample answer from the module's *Try it* on screen. Give the room
  two minutes to find what is wrong with it before anyone speaks.
- **What gets people talking:** the flip test. Pairs give a chat
  assistant the same plan under a neutral and a leading framing and count
  how often it finds the flaws.
- **Discussion:** which of our own checks could a script do, and which
  need a person who knows the biology?
- **Pitfall:** treating valid, tidy output as correct output. Keep asking
  "how would we know if this were wrong?"

### Module 5 – Skills & Standards

- **Worked example:** ask the same small task in a fresh chat with and
  without a short set of standing instructions, and compare what comes
  back.
- **Pitfall:** people paste huge style guides. Keep to the chapter's rule
  of thumb (well under 200 lines; ten good lines beat two hundred vague
  ones).
- **Discussion:** which of our lab's habits are worth writing down, and
  which rule would we need a check for because a model may ignore it?
- **Worth keeping:** rules people come up with during the session;
  candidates for a lab master template.

### Module 6 – MCP & Data

- **Worked example:** read `mcp_servers/sample_mcp_config.json` together,
  line by line, and say what each server could reach and what it couldn't.
- **Security emphasis:** "read-only" ≠ "private" with a cloud model. What
  the tool may read, the provider receives.
- **Discussion:** which of our own data sources would we connect, which
  never, and who decides?
- **Pitfall:** getting lost in how the protocol works. The question for
  this audience is what a connection can reach, not how to build one.

### Module 7 – Agents & Subagents

- **Worked example:** read an agent file together
  (`module_07_agents_and_subagents/agents/themis.md`): what may this agent
  do, what can it not do, and what is only a request in its instructions?
- **To try together:** take a report an agent produced and check three of its
  findings by hand. Were any wrong, and how would you have known?
- **Pitfall:** over-enthusiasm for autonomy. Keep returning to "how would
  you know it is right?"
- **Discussion:** which job in our lab would we hand to an agent, and what
  would we want to see before trusting the result?

### Module 8 – Hackathon

- The hackathon is an optional closing event. The course is complete after
  Module 7, so decide as a group whether you hold one, and let people join
  or not as they like.
- See `module_08_hackathon_and_projects/README.md` for timing, rules and
  judging.
- **Mentors:** at least one per 3 teams. At the plan review, approve a
  team's plan only once its evaluation plan is filled in (outcome, ground
  truth, baseline, threshold).
- **Prepare:** public datasets per track, tested to load; a failure zoo
  starter for Track C; a small PDF set for Track B. The no-code track needs
  only a chat assistant. The other tracks do need software, so teams that
  choose them sort out their installs the week before, not on the day.

## Handling common questions

| Question | Suggested answer |
|----------|------------------|
| "Can I use my real data?" | Only if its classification allows the tool you use. In this course: public or synthetic only. |
| "Which model should I use?" | The one that passes your evaluation for your task at acceptable cost and privacy. Measure it. |
| "Isn't this replacing analysts?" | It shifts work from writing to specifying and verifying. The verification skills in this course are the point. |
| "The model gave a different answer than yesterday." | Expected. Record versions; measure consistency (Module 3). |
| "Is this allowed by the journal?" | Check the journal's policy; disclose use; humans remain responsible. See the References page. |

## Keeping the course current

AI tools change monthly. After each run of a module:

- Update the facts, links and screenshots that went out of date, and the
  date on the *AI-researched* box you rechecked
- Record what confused people: use **Report a problem** in the dashboard,
  or open an issue on the course repository
- Bump the version line in `CLAUDE.md`/templates if they changed
- Submit changes via pull request

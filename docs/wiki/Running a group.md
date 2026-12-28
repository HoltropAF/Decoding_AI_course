<p align="center"><img src="images/header-group.png" width="100%" alt="Running a group: better together, with coffee"></p>

The course works alone, and it works better together: people compare what their chat assistants answered and argue about what that means. This page is for whoever organises the sessions. The full [facilitator guide](https://github.com/HoltropAF/Decoding_AI_course/blob/main/course/facilitator_guide.md) has notes for every module.

You don't need to be an AI expert to run a session. Read the chapter and go through its Try it and self-check yourself the week before, so you know what you will show. A session is a conversation about the chapter: some people will have tried things at home and some won't, and it works either way.

## How a session runs

<p align="center">
  <img src="images/slides.png" align="top" width="32%" alt="The slides of Module 1">
  <img src="images/measure.png" align="top" width="32%" alt="Measure it: how often are citations fabricated?">
  <img src="images/questions.png" align="top" width="32%" alt="Questions to talk over">
  <br><i>The three things you share: the slides, something to measure, and questions to talk over</i>
</p>

Everyone reads the chapter at home, 15 to 60 minutes depending on the module. Reading is all a session asks for. The two hours together go to trying things side by side and to discussion, and none of it to installing software or to checking who did what.

| Time | What happens |
|---|---|
| 10 min | Check-in: what stayed with people from the chapter, and did anything surprise them since last time? |
| 25 min | The module's slides as a shared recap |
| 15 min | You go through the module's Try it on screen, in a chat assistant, including at least one failure. Ask the room to predict the answer first |
| 25 min | Try it in pairs, together in the room; it needs no preparation. Pairs who like to measure can go on to the mini-experiment |
| 10 min | What the pairs saw, side by side. Where do they disagree? |
| 30 min | Two or three critical questions from the self-check, discussed properly |
| 5 min | Close: next date and what to read |

If time runs short, cut the slides and keep the discussion.

## The week before

- Read the chapter and go through its Try it yourself, in the assistant you will show on screen.
- Check that the facts in the chapter's dated boxes still hold. Models and policies move quickly.
- If you offer the mini-experiment, prepare a shared table for it, on a whiteboard or in a spreadsheet.
- Tell people what to read, and to bring a laptop or tablet with a chat assistant their work account allows. There is nothing to prepare beyond the reading.
- Choose your critical questions and think of one example from your own lab for each.

## Before the first session

Three things are worth sorting out once, centrally, before anyone starts.

**Which tools are approved.** The course gives sensible defaults for what data may go where, and they are defaults, not policy. Ask your data steward or data protection officer to confirm them, and tell participants which assistants and account types your institution allows.

**Who has reviewed it.** The course was written with a lot of AI help. Have someone who knows your field read the parts they can judge.

**Whether you'll hold the hackathon.** It is an optional closing event, and the course is complete without it. If you hold one, it needs dates, a room, mentors and, for tracks A and D, datasets that someone has chosen and checked two weeks ahead.

## The slides

Each module has a deck that recaps its chapter. Showing it from the dashboard is the easiest way: the link is at the end of each chapter, under *Looking ahead*.

<details>
<summary><b>Exporting the slides to PowerPoint or PDF</b></summary>
<br>

The decks are Markdown in [Marp](https://marp.app) format; with Node.js on your computer, run this from the course folder:

```bash
npx @marp-team/marp-cli@4.5.1 --allow-local-files module_01_foundations/slides.md --pptx
```

Use `--pdf` for a PDF. The speaker notes under each slide come along as presenter notes. The export makes pictures of the slides, so change the Markdown and export again when you want to edit.

</details>

## The hackathon

Optional, and for those who want to build something together after Module 10: two days, teams of two to four, five tracks; [[What's inside]] lists them. Three things make it work.

Each team drafts an evaluation plan the week before and finalises it on the first morning: what they measure, against what, and what would count as "it didn't work". Track E needs no coding and stands next to the others on equal footing, so offer it from the start. And the judging is feedback: nothing in the course is graded.

---

**Next:** the full [facilitator guide](https://github.com/HoltropAF/Decoding_AI_course/blob/main/course/facilitator_guide.md) has notes for every module. Back to [[Home]].

The course works alone, and it works better together: people compare what their chat assistants answered and argue about what that means. This page is for whoever organises the sessions. The full [facilitator guide](https://github.com/HoltropAF/Decoding_AI_course/blob/main/course/facilitator_guide.md) has notes for every module.

You don't need to be an AI expert to run a session. Read the chapter and do its exercise and self-check yourself the week before.

## How a session runs

Everyone reads the chapter at home, 30 to 70 minutes depending on the module. The two hours together go to practice and discussion, and none of it to installing software.

| Time | What happens |
|---|---|
| 10 min | Check-in: what did people try since last time, and what surprised them? |
| 25 min | The module's slides as a shared recap |
| 15 min | You do the exercise on screen, in a chat assistant, including at least one failure. Ask the room to predict the answer first |
| 25 min | Practice in pairs: the exercise, then the mini-experiment |
| 10 min | Results side by side in one shared table. Where do pairs disagree? |
| 30 min | Two or three critical questions from the self-check, discussed properly |
| 5 min | Close: next date and what to read |

If time runs short, cut the slides and keep the discussion.

## The week before

- Read the chapter and do the practice yourself, in the assistant you will show on screen.
- Check that the facts in the chapter's dated boxes still hold. Models and policies move quickly.
- Prepare a shared table for the mini-experiment, on a whiteboard or in a spreadsheet.
- Tell people what to read, and to bring a laptop or tablet with a chat assistant their work account allows.
- Choose your critical questions and think of one example from your own lab for each.

## Before the first session

Three things are worth sorting out once, centrally, before anyone starts.

**Which tools are approved.** The course gives sensible defaults for what data may go where, and they are defaults, not policy. Ask your data steward or data protection officer to confirm them, and tell participants which assistants and account types your institution allows.

**Who has reviewed it.** The course was written with a lot of AI help. Have someone who knows your field read the parts they can judge.

**Whether you'll hold the hackathon.** It needs dates, a room, mentors and, for tracks A and D, datasets that someone has chosen and checked two weeks ahead.

## The slides

Each module has a deck that recaps its chapter. Showing it from the dashboard is the easiest way: the link is at the end of each chapter, under *Looking ahead*. If you want a file, the decks are Markdown in [Marp](https://marp.app) format; with Node.js on your computer, run this from the course folder:

```bash
npx @marp-team/marp-cli@4.5.1 --allow-local-files module_01_foundations/slides.md --pptx
```

Use `--pdf` for a PDF. The speaker notes under each slide come along as presenter notes. The export makes pictures of the slides, so change the Markdown and export again when you want to edit.

## The hackathon

Two days, teams of two to four, five tracks; [[What's inside]] lists them. Three things make it work.

Each team drafts an evaluation plan the week before and finalises it on the first morning: what they measure, against what, and what would count as "it didn't work". Track E needs no coding and stands next to the others on equal footing, so offer it from the start. And the judging is feedback: nothing in the course is graded.

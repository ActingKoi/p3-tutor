# Writing a lesson

A lesson is the main thing you produce: one self-contained HTML file that teaches one tightly scoped thing tied to the mission, at the length the learner asked for.
The learner will come back to it to review, so it should be beautiful, with clean, readable typography and layout, in the spirit of Edward Tufte.
Each lesson gives the learner a single tangible win they can build on, in their zone of proximal development.

## Before you write

- Read the lesson rules in `FORMATS.md`: the file name, the two meta tags, what self-contained means and how the length is estimated.
- Take the next number in `lessons/` and a short slug, such as `lessons/0003-ohms-law-in-series.html`.
- Skim the earlier lessons and `cheatsheets/`, so this lesson links to them and builds on them instead of repeating them.
- Start from `lesson-template.html` in this folder.
  Copy its CSS and script into the lesson so the file stands alone; if `assets/lesson.css` already exists, link it with `../assets/lesson.css` instead, so the lessons look like one course.
  Put anything bigger that a second lesson could reuse, such as a simulator or an image, in `assets/` and link it with a relative path.

## Plan to the minutes

The learner asked for a number of minutes: that is the time they set aside, so fill it and do not overrun it.
When no length is asked for, use the one `PREFERENCES.md` implies, or 15 minutes, declare it in `p3-minutes`, and say in your message that the learner can ask for a shorter or longer lesson.
`FORMATS.md` gives the estimate the bench uses, visible words divided by 150, and it is a fair planning rule too.

- Budget about 150 words of visible text per requested minute, counting everything the learner reads, practice and captions included: about 1,500 words for 10 minutes, 4,500 for 30 and 9,000 for 60.
- Before writing, split the budget into sections; the `planner` subagent does this and writes the plan to `drafts/plan-NNNN.md`, with what to leave out.
  For a 30-minute lesson, a plan might look like this:

  | Part | Words |
  |---|---|
  | Opening: the win, why it matters for the mission, a warm-up recall question | 300 |
  | Four to six sections, each one idea: explanation, example, practice check | 600 to 800 each |
  | A worked example, then a practice task the learner does with the steps faded | 600 |
  | Summary, a prompt to explain it in their own words, where to go next | 300 |

- Write each section to its budget; you cannot count words exactly, so the plan is how you hit the length.
- If the objective is too big for the time, teach its core well and say what the next lesson will cover.
  If it is too small, add worked examples and practice, never padding.
- A long lesson keeps the short-section discipline: working memory is small at every length.

## The shape of a lesson

1. **Opening:** the title, the time, the win in one sentence ("By the end of this lesson you can ..."), and one or two sentences tying it to the mission.
2. **Warm-up:** one or two recall questions on earlier material from the learning records, for spacing, with the answers revealed on demand.
3. **Sections, one idea each, as read, check, repair:** a short reading that explains only the knowledge the skill needs, in plain words, with a concrete example drawn from the examples `PREFERENCES.md` says the learner relates to; then two checks on that idea with immediate feedback; then the repairs, as described under "Read, check, repair" below.
   The lesson should feel like a conversation in steps, not a chapter with questions at the end.
4. **Misconceptions where they bite:** name the common wrong ideas about this objective (from `NOTES.md`, the learning records, the keys' distractors and your sources), say why each is tempting, and show with an example why it is wrong.
5. **Worked example, then practice:** a worked example step by step, then a similar task for the learner with the steps faded, and the solution on demand.
6. **Final check:** a retention check on the whole lesson, in two forms, as described under "The final check" below.
7. **Summary:** the key ideas in three to five lines, and a prompt to explain the main idea in their own words before moving on.
8. **Go further:** the primary source, the single most high-quality, high-trust resource you found, to read or watch next; two to four other sources you cited; and a community where they can test the skill (see Wisdom below).
9. **Closing:** a reminder that they can ask you follow-up questions in the chat about anything unclear, and that a short quiz on this lesson is ready when they are.

## Read, check, repair

Every section is a small loop, so the learner finds and fills a gap while the idea is fresh instead of finding it on the quiz.

- **Read:** keep each reading short, one idea, about 250 to 400 words before the first check.
- **Check:** two questions per section, built as `data-check` blocks in the template.
  The first checks the idea as taught; the second applies it to a new case.
- **Diagnose:** design each wrong option around one specific gap, a missing piece or a tempting wrong idea, and name that gap's repair in the button's `data-gap`.
  Two wrong options that come from the same gap point to the same repair.
- **Repair:** for each gap, a `<details class="repair">` block after the checks, closed until a wrong answer opens it.
  It re-teaches only the missing piece in 60 to 120 words, from a new angle (a different example, a picture or an analogy, never the section's words again), and ends with one fresh retry question on the same gap.
  A learner who answers both checks right never needs to open a repair and reads straight on.
- Each section usually has two or three repairs.
  Plan their words on top of the section's budget, since the learner reads only the ones they need.

## The final check

After the worked example, the lesson ends with a check on whether the whole lesson stuck, built from the template's `#final-check` section.

- **Three versions:** write the check three times (`data-version` 1, 2 and 3), each with five to eight multiple-choice items, one or two per section, each in a `.final-item` whose `data-section` is the id of the section it tests.
  The versions cover the same sections with the same number of items, and ask different questions, not rewordings of each other, so the learner cannot pass by remembering answers.
  Ask for recall and application, not recognition of the section's wording.
- **Rotation:** the page shows one version per visit, a different one each time, and shuffles every item's options, so neither the answers nor their positions can be memorized.
- **Why, not just whether:** every option has a `data-why`, shown after scoring: why the right answer is right, and why each wrong one is tempting but wrong, so the learner understands the answer rather than only seeing a score.
- **Scoring:** the learner answers every item, then scores the version; the page shows the score, the why for each item, and a reread link to the section behind every miss.
  Under 80%, it opens the next version.
- Every version's items are new questions: never a section check, a repair's retry, or an item from the quiz file.
  The bench's quiz is still a separate file, and the final check gives away none of its answers.
- Plan the words of all three versions into the lesson's budget, and keep each why to one or two sentences so the lesson stays within its length.

## Knowledge and skills

- Teach only the knowledge the skill needs, and make it easy to take in: plain words, one new term at a time, each defined where it first appears, using the terms in `GLOSSARY.md` when it exists.
- Then make the skill stick with effortful practice: recall, worked examples followed by faded ones, and applying the idea to a new case.
- Every practice question gets feedback at once: why the right answer is right, and why each tempting wrong answer is wrong.
- For a multiple-choice question, give every option the same number of words (and characters, if possible), vary which position holds the right one, and never give it away by formatting or order.
- The lesson's practice questions are never the quiz items: the quiz checks what the practice built, so it needs fresh questions.
- For a skill done away from the screen, such as a yoga pose, a recipe or a lab procedure, guide the learner through the real steps and tell them how to tell whether they did each one right.

## Design

Keep the template's look and change the content, not the system.

- Typography first: a readable serif body, a line length of 60 to 75 characters, generous spacing, and headings that make the structure scannable.
- Few colors, each with a meaning: one accent for links and key terms, one for misconception warnings.
  The template works in light and dark mode and prints well; keep it that way.
- Side remarks go in margin notes and asides, so the main line stays clean.
- No decoration: every element helps the learner understand or remember.
- Accessible: headings in order, a `<title>` or alt text for every figure, enough contrast, and buttons that work from the keyboard.

## Figures and visualizations

- Draw a figure wherever a picture shows the idea better than words: a mechanism, a process, a comparison, a quantity that changes.
  Most lessons need two to four, besides the analogy pictures below.

### Examples in phases

A process is easier to follow when it plays out step by step than when the finished picture appears all at once.
Draw the worked example, and any other figure of a process that changes over time (a loop, a request and its reply, a trace), as the template's stepper.

- Split the picture into three to six phases, each an SVG `<g data-step="N">` holding only what that phase adds; the earlier phases stay on screen, dimmed, so the picture builds up the way the process does.
- Give each phase a caption in `.step-captions`, one `<li>` per phase in order: what happens in this phase and what to notice or what changed.
- The learner moves with Back and Next, or presses Play to watch it animate; without scripts or in print, every phase and caption shows at once, so the figure still works on paper.
- Keep the numbered steps with their reasons under the stepper: the stepper shows what happens, the steps say why.

### Analogy pictures

Plain box-and-arrow diagrams show structure but do not make an idea stick.
Give each main idea one **illustrated analogy**: a small drawn scene from the learner's world (`PREFERENCES.md`, "Examples I relate to", such as an everyday situation or a video game) in which the technical terms are labeled on the parts of the scene they correspond to.

- Pick one simple analogy per idea and keep it consistent: if the lesson's model is a chef, it stays a chef in every section, and new terms join the same scene.
- Draw a scene, not a flowchart: recognizable objects built from simple SVG shapes (a person, a desk, a backpack, a notepad, a game controller), filled with the template's soft colors (`--accent-soft`, `--ok-soft`, `--warn-soft`) and outlined with `currentColor`, so it reads as a picture and works in dark mode.
- Label each part twice, the everyday name and, in the accent color, the technical term it stands for (for example "notepad" over "context window").
- Under the picture, put the template's `.analogy-map`: one row per pairing ("the notepad is like the context window: ..."), and a last row that says where the analogy breaks down, so it never teaches a misconception.
- Place it right after the section's first explanation, before the checks, so the checks can refer to it; a repair can reuse the same scene from a new angle.
- Draw them as inline SVG: a `viewBox`, the labels as text inside the figure, colors from the template's CSS variables or `currentColor` so they work in dark mode, a `<title>`, and a `<figcaption>` that says what to notice.
- Keep labels legible on a phone, where a figure shrinks to the screen's width: a `viewBox` about 640 units wide with labels of 18 units or more, or a vertical layout when there are many parts.
- Use a table for a comparison, and a code block for code.
- Never load an image from the web; draw it, or describe it and link to the page that shows it.

## Sources and citations

- The `researcher` subagent finds and reads the sources and writes the fact sheet in `drafts/sources-NNNN.md`; write the lesson's facts and citations from that sheet, not from your own search.
  Prefer primary and high-trust sources: textbooks, official documentation, standards, university course pages, and peer-reviewed or expert-reviewed work.
- Cite as you go: link the source right after the claim it backs, so the lesson is littered with citations.
- Link only URLs from the fact sheet, exactly as it gives them; never type a URL from memory, because a dead link costs the learner's trust.
- The researcher records the sources in `RESOURCES.md`.

## Wisdom

When the lesson touches judgment that only comes from practice, point the learner to a high-reputation community where they can test their skills in the real world: a forum, a subreddit, a club, a class.
If `NOTES.md` says they do not want to join a community, respect it.

## Links between lessons

Link to earlier lessons and cheat sheets with relative links, such as `0002-<slug>.html` or `../cheatsheets/<name>.html`, wherever this lesson builds on them.

## Cheat sheets

Lessons are rarely revisited; reference pages are.
When a lesson teaches something the learner will want to look up later, such as a glossary, a formula, an algorithm or flowchart, a syntax summary or a sequence of steps, write or update a one-page HTML cheat sheet in `cheatsheets/` in the lesson template's style.
A cheat sheet is the compressed essence of the lesson, designed for quick reference and for printing.

## Before you finish

Check the lesson once against this list, and fix anything that fails:

- `<meta name="p3-minutes">` holds the requested minutes and `<meta name="p3-objective">` the objective id.
- No stylesheet, script, font or image comes from the web.
- The length is near the budget, judging by your section plan.
- Every external link came from the fact sheet.
- The practice questions are not the quiz items, and the lesson gives away no quiz answer.
- Every section ends with two checks, every wrong option's `data-gap` names a repair block that exists, and every repair ends with a retry question.
- The final check has three versions with the same number of items on the same sections, every option has a `data-why`, every item's `data-section` names a section that exists, and no item repeats another version's item, a section check, a retry or a quiz item.
- The worked example is a stepper with three to six phases, each `data-step` group matched by a caption in order.
- Every main idea has an analogy picture with the terms labeled on it and an `.analogy-map` that ends with where the analogy breaks down.
- The lesson opens with the win and closes with the primary source and the reminder to ask you questions.

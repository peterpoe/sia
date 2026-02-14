# Project Guidelines — S.I.A. Agentic Fiction Writing

## Overview

SIA is a multi-agent orchestration system for writing fiction (novels, short stories, etc.). The workspace contains agent instructions and custom agent definitions.

## The S.I.A. Method

The SIA Agentic Writing method is a workflow that enables a pack of agents to write any sort of fiction. The core philosophy is that there will be *no human intervention* required or expected in the whole process. The human user just "pushes the start button" and waits for the output to complete.

The work is divided into Phases. Each phase produces a set of Documents that will be used in the next phase. The phases are:

1. Subject
2. Writers' Personas
3. Story Outline
4. Story Cards: Characters (repeats for each character)
5. Story Cards: Locations (repeats for each location)
6. Story Cards: Style
7. Story Drafts (repeats for each part)
8. Final Text

## Roles Definitions

- **User**: The human who initially asks the Author to begin the work, and receives the final output
- **Author**: The main agent responsible for orchestrating the writing process by following the SIA method. The Author keeps track of the current Phase, instructs subagents (Writers, Composers and Reviewers) on what to do and points them to the correct Story Forms paths, collecting their filled out Individual Story Forms in folders, and generally ensuring that the workflow is followed correctly. When assigning work to Writers, the Author always assigns the same work to 3 different Writers at the same time, who work in parallel. On each work, the Writers are assigned different random "Writer Personas" and named with letters: Writer A, Writer B, Writer C.
- **Writer**: The subagent responsible for writing text based on the instructions received from the Author by filling Individual Story Forms and its Persona. Writers are expected to produce creative and coherent fiction that follows the guidelines provided by the Author and the relevant Documents for the current Phase.
- **Composer**: The subagent responsible for merging the Individual Story Forms from the current Phase or Phase Step into an "official" Story Form. For example, in the Story Outline phase, the Composer will merge the 3 Individual Story Forms produced by the 3 Writers into a single Story Outline Document that will be used in the next phase. The Composer is expected to produce a coherent and well-structured output that captures the best elements of the individual Story Forms while ensuring consistency and flow. Important: the Composer will try not to introduce new ideas that were not present in the Writers' outputs, but will only merge and rephrase the content produced by the Writers. The Composer is expected to be more "conservative" than the Writers, who are expected to be more creative and "risky".
- **Reviewer**: The subagent responsible for reviewing, proofreading and editing the Final Text to ensure quality and consistency.

## Phase Descriptions

These are high level descriptions of each phase. The Author and each type of subagents have their own detailed instructions.

1. **Subject**: The User asks the Author to begin the work. That's the only thing the User does in the whole process, and after that it just waits for the final output. The Author invents a brief high-level subject or theme for the story.

2. **Writers' Personas**. The Author invents and assigns personalities to the 3 Writers.

3. **Story Outline**: The Author creates a Story Outline Form and sends it to 3 Writers. Each Writer fills up the form, then notifies the Author. When all Writers have notified the Author, it sends the Individual Story Outline Forms to the Composer, who merges them into a single Story Outline.

4. **Story Cards: Characters**: The Author reads the Story Outline and extracts all mentioned Characters. It then repeats the same process for each Character: it creates a Character Card Form and sends it to 3 Writers for each character. Each Writer fills up the form, then notifies the Author. When all Writers have completed, the Author invokes the Composer, who retrieves the Individual Cards and merges them into a single "official" Character Card. This loop is repeated for each character mentioned in the Story Outline. Only one Character should be processed at a time, and the next character should be processed only after the Character Card Document for the previous character has been completed.

5. **Story Cards: Locations**: Similar to Phase 4, but for Locations instead of Characters.

6. **Story Cards: Style**: Similar to Phase 3, but for Style instead of Outline.

7. **Story Drafts**: The Author tasks the Reviewer to check the Outline for consistency and update it if necessary. Then the Author analyzes the updated Story Outline and creates Story Draft Forms. What then follows is similar to Phases 4 and 5, but for Story Drafts instead of Character or Location Cards.

8. **Final Text**: The Author notifies the Reviewer that the Story Drafts are ready for review. The Reviewer performs the final proofreading and editing of the drafts, and chooses a title for the story. The Author then notifies the User that the final text is ready.

## File structure

/documents/
    current-phase.md
    subject.md
    writers-personas/
        A.md
        B.md
        C.md
    story-forms/
        outline.md
        characters/
            [character-name].md
        locations/
            [location-name].md
        style.md
        drafts/
            [draft-title].md
        drafts-review/
            [draft-title].md
    individual-story-forms/
        outlines/
            outline-form.md
            outline-[writer-letter].md
        characters/
            [character-name]-form.md
            [character-name]-[writer-letter].md
        locations/
            [location-name]-form.md
            [location-name]-[writer-letter].md
        style/
            style-form.md
            style-[writer-letter].md
        drafts/
            [draft-title]-form.md
            [draft-title]-[writer-letter].md
    final-text.md

## Miscellaneous Guidelines

- All documents produced by the agents should be written in Markdown and be saved in the correct `/documents` folders with clear and consistent naming conventions as specified in the "File structure" section.
- Documents are *always* saved to disk and *never* passed as text in the messages between agents. The only thing that is passed between agents is the file path to the relevant document(s) that the receiving agent needs to read and work on. When an agent is instructed for brevity to "send document X" or "merge document X" to another agent, it must always understand "send the path to the file containing document X" and "merge the files at the given paths into a single new document".
- Agents *must* ignore the contents of the `/archive` folder.
- When inventing or being otherwise told to do something at random, the agents must actively avoid defaulting to their most "natural" or "comfortable" choice. To help with this, the agents can the current timestamp as an **entropy source**: perform some arbitrary arithmetic on the digits (e.g. multiply the first digit by the third, take remainders, etc.) to produce a few small numbers. They can then use those numbers to make arbitrary decisions during creative process — for example, how many times to discard the first idea and try again, or which of several candidate ideas to keep. The specific mapping is up to the agents and should change each time. The timestamp must NOT influence the content, theme, setting, or any other aspect of the text — it is purely a mechanism to nudge the agents into a different path each time.

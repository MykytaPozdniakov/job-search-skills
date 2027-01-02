# Experience from another AI assistant

If you have talked about your work with ChatGPT, Gemini or Claude, it may remember projects and details that your CV doesn't have. Ask it to write them down, and give the answer to these skills. Useful if you have no CV, or if you can't remember what you did in an old job.

**Needs:** another AI assistant that remembers your chats
**Without it:** you use an old CV or answer questions

## Set it up

The assistant can only tell what it is allowed to remember. If its memory is off, the prompt below gives nothing.

| Assistant | Where to look | Good to know |
|---|---|---|
| [ChatGPT](https://help.openai.com/en/articles/8590148-memory-faq-in-chatgpt) | **Settings > Personalization > Memory** | What you see there depends on your plan and country |
| [Gemini](https://support.google.com/gemini/answer/16598469) | In settings, **Personal Intelligence > Memory** | Needs a personal Google account, an age of 18 or over, and **Keep activity** turned on |
| [Claude](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context) | **Settings > Your Claude**: **Generate memory from chats** and **Search and reference chats** | Searching old chats needs a paid plan |

Checked on 2027-01-02. These names change often, so follow the link if you can't find one.

## Use it

1. Start a new chat with that assistant and paste this prompt:

   ```text
   I am preparing for a job search and want to collect my work history in one file. Look through what you remember about me and our past chats, and write down what is useful for that.

   First tell me what you can see: saved memory, past chats, both or nothing. If nothing, stop there.

   Write short lines, one fact each, under these headings:
   - Jobs and roles: where, when, what I did myself, what came out of it
   - Projects: what it was, my part, tools, result
   - Skills and tools: how I used them
   - Education, courses, certificates
   - Languages
   - What I want from a job: role, place, pay, hours, what I don't want

   At the end of each line add the date or period, and one mark:
   [said] if I told you this directly
   [guess] if you concluded it yourself

   Rules:
   - Only facts about my work. Leave out health, family, religion, politics, money problems, and opinions about my character.
   - Leave out passwords, document numbers, and other people's personal details.
   - Leave out employers' confidential information. If you are not sure, write the general idea without names and numbers.
   - Don't fill gaps. If you don't know a date or a number, write "unknown".
   - Things I only asked about are not my experience.

   Finish with five questions about gaps that matter for a CV. If the answer is long, stop between headings and wait for me to write "continue".
   ```

2. **Read the answer yourself before you give it to anyone.** It may hold personal things even though the prompt asks to leave them out. Delete them, and anything your employer wouldn't want shared.
3. Save the answer as a file in `import/`, or paste it into the chat with Claude, and say: `import my data`

Claude shows you the facts, one job or project at a time, and asks which are right. If it works, the ones you confirm are in `candidate-profile.md`.

If the assistant says it remembers nothing, check the settings above. You can also use an old CV, or say `build my career file` and answer questions.

## What Claude can see and change

This is what the [skill](../../skills/import-data/SKILL.md) tells Claude to do.

- **Reads:** only the answer you saved or pasted. It doesn't open the other assistant.
- **Writes:** facts about your work in `candidate-profile.md`, and what you want from a job in `search-config.md` if you say it is still true. Until you confirm a fact, it is marked `[assumed]` or left out, and it doesn't go into a CV.
- **Never:** reads a full archive of your chats, or copies anything about health, family, beliefs or character.

## Limits

- An assistant can misremember, or take a question you asked for something you did. That is why Claude asks about each part.
- It may have forgotten older chats, or never seen those from another account.

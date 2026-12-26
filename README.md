# urdu-not-hindi

**Stop AI from answering Urdu speakers in Hindi.** Free skill and copy-paste prompt for Claude, ChatGPT and Gemini. Urdu and Roman Urdu.

*Aap Urdu bolte hain aur AI Hindi mein jawab deta hai? Ye free skill us masle ko kam karne ke liye hai.*

## Why it happens

- Spoken everyday Urdu and Hindi sound nearly the same, so speech recognition can write your Urdu in Hindi script.
- Models can leak Devanagari into Urdu text ([research](https://arxiv.org/abs/2609.10758)).
- Settings and one-line instructions often do not cover voice, captions and files.

## Fix it in 3 steps

1. **Microphone:** set the app's voice language to Urdu. [How](docs/voice-settings.md)
2. **Assistant:** paste a [ready prompt](prompts/paste-anywhere.md), or install the skill.
3. **Files you publish:** check them: `python3 skills/urdu-not-hindi/scripts/check_hindi.py yourfile.srt`

## Install the skill

- **Claude app:** download this repo as ZIP, zip the `skills/urdu-not-hindi` folder, and upload it under Skills.
- **Claude Code:** copy `skills/urdu-not-hindi` into `~/.claude/skills/`.
- **Other agents that read SKILL.md:** copy the same folder into their skills directory.

## Honest limits

- It lowers Hindi mistakes. It cannot promise zero.
- It cannot change an app's speech-to-text or voice accent. That needs the app settings, or a fix from the AI company.
- The skill has not yet been measured across models. Test reports are welcome.

## Help out

Found a Hindi word slipping through, or a setting that changed? [Open an issue](../../issues) with the app, what you said and what came back (remove private details). If this helped you, a star helps other Urdu speakers find it.

## Roman Urdu mein

1. App mein voice ki zubaan **Urdu** set karein.
2. `prompts/paste-anywhere.md` wala text apne AI mein paste karein, ya skill install karein.
3. Phir bhi Hindi aaye to issue kholein, hum list behtar karenge.

MIT License. Started by Muhammad Zeeshan (Zee.Sy Tech), Karachi.

## Keeping it up to date

Saw Hindi slip through? Open an issue with the exact text. The `urdu-maintainer` agent in `.claude/agents/` turns reports into word-list fixes and tests; a person approves before anything is published.

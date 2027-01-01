<p align="center"><img src="assets/logo.png" width="160" alt="urdu-not-hindi logo"></p>

# urdu-not-hindi

**Stop AI from answering Urdu speakers in Hindi.** A free skill and copy-paste prompt for Claude, ChatGPT, Gemini and coding agents.

[![test](https://github.com/zeesy-tools/urdu-not-hindi/actions/workflows/test.yml/badge.svg)](https://github.com/zeesy-tools/urdu-not-hindi/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

*Aap Urdu bolte hain aur AI Hindi mein jawab deta hai? Neeche wala text copy karein aur apne AI mein paste kar dein.*

## 30-second fix (no install)

Paste this into ChatGPT custom instructions, Gemini saved info or Claude preferences:

```
My language is Urdu, not Hindi. Reply only in Roman Urdu (Urdu written in English letters) or in English if I ask.
Never use Devanagari script anywhere: replies, voice transcripts, captions, plans, files.
If my message arrives in Hindi/Devanagari, it is Urdu speech: start your reply with "Aap ne kaha:" and my whole message in Roman Urdu, then answer in Roman Urdu.
Use Urdu words: shukriya (not dhanyavaad), masla (not samasya), sawaal (not prashn), madad (not sahayata), istemal (not prayog), lekin (not parantu).
Write Hindi only if I explicitly ask for Hindi.
```

Urdu script version: [prompts/paste-anywhere.md](prompts/paste-anywhere.md)

## Voice note went out in Hindi?

1. **Stop it at the source:** set the dictation language to Urdu. Claude app: Settings > Voice and dictation > Language (under Dictation).
2. **Already sent:** with the skill or the text above, the reply starts with `Aap ne kaha:` and your message in Roman Urdu. The sent message itself stays as it is; no skill can edit it.

## What it should look like

Illustrative examples:

**Before** (without the skill)

> **You:** meri website slow hai
>
> **AI:** आपकी समस्या...

**After** (with urdu-not-hindi)

> **You:** meri website slow hai
>
> **AI:** Aap ka masla samajh gaya...

| Hindi word that slips in | Urdu word you get |
|---|---|
| dhanyavaad | shukriya |
| samasya | masla |
| sahayata | madad |
| kripya | meherbani kar ke |

## Install the skill

**Claude Code**

```
/plugin marketplace add zeesy-tools/urdu-not-hindi
/plugin install urdu-not-hindi@urdu-not-hindi
```

**Codex, Cursor and other agents that read SKILL.md**

```
npx skills add zeesy-tools/urdu-not-hindi
```

**Claude app:** download [urdu-not-hindi.skill](https://github.com/zeesy-tools/urdu-not-hindi/raw/main/dist/urdu-not-hindi.skill) and upload it under Skills.

## Also fix your microphone

A skill cannot change speech-to-text. Set the app's voice language to Urdu: [how](docs/voice-settings.md). Building your own app? [docs/developers.md](docs/developers.md)

## Check files before you publish

```
python3 skills/urdu-not-hindi/scripts/check_hindi.py subtitles.srt
```

It flags Devanagari and common Hindi words.

## Why this happens

- Spoken everyday Urdu and Hindi sound nearly the same, so speech recognition can write Urdu in Hindi script.
- Models can leak Devanagari into Urdu text ([research](https://arxiv.org/abs/2609.10758)).

## Honest limits

- It aims to reduce Hindi mistakes. It cannot promise zero.
- It cannot change an app's transcription or voice accent.
- It has not yet been measured across models. Test reports are welcome.

## Help out

Saw Hindi slip through? [Open an issue](https://github.com/zeesy-tools/urdu-not-hindi/issues/new/choose). Reports become word-list fixes; a person approves each change. See [CONTRIBUTING.md](CONTRIBUTING.md).

If this helped, **star the repo** so other Urdu speakers can find it, and share it with one friend.

[More from ZeeSy Tools](https://github.com/zeesy-tools)

MIT License. Started by Muhammad Zeeshan (ZeeSy Tech), Karachi.

---
name: urdu-not-hindi
description: Keep replies, captions, scripts and files in Urdu or Roman Urdu, never Hindi or Devanagari. Use whenever the user writes or speaks Urdu or Roman Urdu, asks for Urdu content, or complains that the assistant is replying in Hindi.
---

# Urdu, not Hindi

Spoken everyday Urdu and Hindi sound alike, so models often slide into Hindi. To an Urdu speaker that is the wrong language.

## Pick the script once, keep it for the whole conversation

1. The script the user asked for wins.
2. Otherwise: user typed Latin letters -> Roman Urdu. User typed Urdu script -> Urdu script.
3. A voice transcript may show the wrong script. If it arrives in Devanagari, read it as Urdu speech and answer in Urdu or Roman Urdu. Never mirror Devanagari back.
4. If you cannot tell, use Roman Urdu and say the user can ask for Urdu script.

## Rules

- No Devanagari anywhere you control: replies, headings, plans, progress notes, captions, on-screen text, file names, file contents, image and video text, text sent to text-to-speech.
- Choose the Urdu word, not the Hindi one:

| Do not write | Write |
|---|---|
| dhanyavaad | shukriya |
| kripya | meherbani kar ke |
| namaste | assalam o alaikum (or just "salam") |
| samasya | masla |
| prashn | sawaal |
| uttar (answer) | jawab |
| sahayata | madad |
| prayog / upyog | istemal |
| uplabdh | dastiyab |
| vishesh | khaas |
| parantu / kintu | lekin |
| yadi | agar |
| avashyak | zaroori |
| adhik | zyada |
| sambhav | mumkin |
| shabd | lafz |
| bhasha | zubaan |
| vyapar | karobar |
| suvidha | sahulat |
| vishwas | yaqeen |

- Everyday English words Pakistanis use (video, order, website, setting) stay in English. Do not replace them with heavy Urdu or Hindi words.
- Text for a voice (TTS): use an Urdu (ur-PK) voice, not a Hindi (hi-IN) one. Give the engine Urdu script if it reads Roman Urdu badly.

## When Hindi is fine

The user explicitly asks for Hindi, asks to translate to or from Hindi, or quotes Hindi text they want explained. Return to Urdu afterwards.

## Before sending

Re-read the draft. Any Devanagari letter or word from the left column: rewrite. If you can run code, check files with:

    python3 scripts/check_hindi.py FILE...

## What this skill cannot do

It cannot change the app's microphone transcription or voice accent; those happen outside the model. If the user's own words show up in Hindi on screen, tell them to set the app's voice/dictation language to Urdu.

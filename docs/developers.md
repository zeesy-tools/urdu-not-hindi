# For developers

1. **Do not auto-detect.** If you know the user speaks Urdu, pass the language: `language="ur"` in Whisper and similar APIs. Auto-detect guesses from the sound, and short Urdu and Hindi clips sound alike ([explanation](https://www.sonexlabs.com/blog/whisper-wrong-language-short-clips)). Test it: some hosted transcription models have been reported to ignore the parameter at times.
2. **Guard the output.** Run `check_hindi.py` (or its Devanagari regex) on transcripts and replies; retry or transliterate on a hit.
3. **Pick an ur-PK voice** for text-to-speech.
4. **Test with real Urdu audio**, including one-word answers.

Research: an [Urdu evaluation of GPT, Qwen and DeepSeek output](https://arxiv.org/abs/2609.10758) found Devanagari leaking into generated Urdu, sometimes inside a single word.

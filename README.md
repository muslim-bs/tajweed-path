# Tajweed Path

A gamified Quran recitation and memorisation trainer for the short surahs of Juz ʿAmma (Al-Fatiha as an intro, then An-Nas to Al-ʿAsr).

- Learn: Uthmani text with word meanings and Tajweed rule markers, plus "first words" and "hidden" modes for memorising.
- Recite: an on-device Quran speech model ([whisper-tiny-ar-quran](https://huggingface.co/tarteel-ai/whisper-tiny-ar-quran), ONNX build by omartariq612) checks which words you said. Pass at 70% to unlock the next surah.
- Gentle, teacher-style feedback on missed or unclear words, and a meaning quiz.
- Echo: reverb and delay on your voice through headphones.

The speech model checks words, not Tajweed quality (madd length, ghunnah, qalqalah, pauses). Those are shown as reminders from the text.

Sources: Uthmani text from quranenc.com (via the `quran-json` package), word-by-word meanings from quran.com (via `@kmaslesa/holy-quran-word-by-word-full-data`), verse translation Saheeh International.

`tools/` holds the source template and the script that builds the data.

# Research Case 001 · The Bug That Explains Itself

**Inwalls Research · Steven Townley · Season One**  
Grok for iOS · March 2026 observation · Evidence reference CASE-009

A reply about a watch was on screen. Read Aloud began explaining a bug that makes Read Aloud and Copy return the wrong message. When the copied text appeared in Notes, it described that very bug.

This was the second of two comparisons in a 90-second recording. In both, the opening heard in playback matched the opening pasted into Notes. **Checking the paste against the audio alone would have missed the mismatch.**

**[Watch the 90-second recording](https://hoglegsreceipts.github.io/Inwalls-Release-Index/cases/001/)** · [English captions](captions.vtt) · [Checksums](SHA256SUMS.txt)

The clearest comparison starts at **00:51**. Listen for the description of the Copy button, then compare it with the opening in Notes at **01:06**. The player verifies the redacted MP4 before enabling playback and download.

## Why we published one recording

We chose this 90-second recording because it shows two comparisons in one continuous sequence. You can see the reply on screen, hear what Grok reads aloud, and check what lands in Notes. In the second comparison, Grok describes the very mismatch you’re watching.

Steven Townley recorded six other videos at different times that may show the same Copy and Read Aloud mismatch. Those recordings remain private. The findings here rest on the published recording alone. The six others are not counted as confirmed repetitions.

## What the recording shows

The frame pairs below show the start of each watch reply and the corresponding paste later in the sequence. The app was filmed with a second device. Times are elapsed minutes and seconds.

| Chat reply | Subsequent paste in Notes |
|---|---|
| ![First reply thanks the user for a photo of the watch](watch-a.jpg) | ![The paste begins with a previously reported bug](notes-a.jpg) |
| 00:00.23 · Watch identification | 00:29.10 · A previously reported software bug |
| ![Second reply discusses a close-up of the watch](watch-b.jpg) | ![The paste describes Copy and speech returning the wrong message](notes-b.jpg) |
| 00:43.97 · Watch close-up | 01:06.57 · The desynchronization issue itself |

### Playback sequence

1. **Around 00:10.** The first playback discusses a previously reported bug. A Copy checkmark is visible by 00:10.60. Notes shows the matching opening at 00:29.10.
2. **Around 00:51.** The playback timer resets. Speech describes message desynchronization. A Copy checkmark is visible by 00:52.50. The watch reply is visible again at 00:56.87. Notes shows the second opening at 01:06.57.
3. **Around 01:21.** Playback returns to the first opening. The recording ends without a third paste.

**Correction to the original working report.** The two pasted passages discuss related subjects but begin differently. The speech follows an A–B–A sequence. The first watch reply is visible at 00:00.23, resolving an ambiguous timestamp in the draft.

## Why it matters

A listener relying on speech may have no independent way to tell which reply was selected. Someone copying a quote into a research record could attribute the wrong words to a message. A useful audit compares three things together — the intended reply, the spoken opening and the pasted text.

## How to check your own results

In a conversation you control, use harmless replies with distinct opening words. Record the app version and intended reply before using each control. Compare playback with a paste into a blank note. Record matches as well as mismatches. The original report describes an intermittent issue, so this comparison does not guarantee reproduction.

## Limits and publication notes

- The source report lists iOS 26.3 and client version 1.3.43. These observations describe one recorded session. They do not establish prevalence or current product behavior.
- The recording cannot identify the internal cause, prove cross-account access or establish that entire audio and clipboard payloads match. Bounty statements visible in the app are quoted evidence, not a determination of eligibility.
- The images are cropped excerpts of the researcher's recording. The public video retains the full camera frame, with selective blurring, an elapsed timer and audio from the researcher’s edited copy. The unredacted source remains private. Blurring limits what can be inspected during transitions.
- [Review record](REVIEW.md) · [Publication policy](../../PUBLICATION-POLICY.md) · [Corrections and concerns](../../SECURITY.md) · [Master index](../../README.md)

## Evidence integrity

| File | SHA-256 |
|---|---|
| Original recording as first supplied · private | `8900a9a6599ba5061d1674a196a9f202163fcfb5ec1495b2e97f89d45b4a7967` |
| Researcher’s blurred edit · private | `f0cdce0d17a338fb3bfd8b29a0a7e81393c23041a0fb3daf9a8d1a89804690f0` |
| Public MP4 · 41,251,981 bytes | `057ec043d013a9a73acbf092980e04a2332e39798ff963e7c3b80716dcad0a52` |

All three files contain 2,703 frames over 90.10 seconds. The public MP4 has the same compressed audio data as the blurred edit. The first upload has different audio bytes. A hash allows an exact file comparison when a copy is available. It cannot certify the capture date, prove authenticity or let readers inspect withheld material.

### Offline verification

From this directory in a downloaded copy of the repository, run the following on Linux. On macOS, substitute `shasum -a 256` for `sha256sum`. The 14 parts contain one MP4 split at byte boundaries.

```sh
sha256sum -c SHA256SUMS.txt
cat media/part[0-9][0-9] > Inwalls-001-Full-Frame.mp4
sha256sum Inwalls-001-Full-Frame.mp4
```

Compare the last result with the public MP4 digest above. English captions are an editorial transcription of playback. The statements about bounty scope are part of that playback.

Research and recording by Steven Townley. ChatGPT assisted with evidence comparison, frame selection and editing.

# Research Case 001 · Release review

**Version 1.1 · Publication date December 30, 2026 · Source reference CASE-009**

This case documents message integrity and accessibility in one consumer app session. Its scope is limited to the author's own interactions. The [Inwalls publication policy](../../PUBLICATION-POLICY.md) lists the official rules used for review.

**Version 1.1 update.** The researcher reports six additional recordings made at different times. They remain private and are excluded from the analysis. This update clarifies the evidence selection. The public video, captions, four comparison images and findings are unchanged.

| Review point | Treatment |
|---|---|
| Accuracy and conduct | Separate visible text from reported audio. Correct the timestamp and the distinction between passages. Avoid claims about intent, internal implementation or other accounts. |
| Rights and privacy | Steven Townley authorized publication of his redacted recording, including app speech, and four comparison crops. Blur app transitions and prior note content. Withhold both private inputs. |
| Research and security | Offer a benign comparison using nonsensitive test messages. No active payloads or third-party access. No GitHub user data was used as a research dataset. |
| Verification limits | The frame pairs document differing text. The video supplies timing and speech. Blurs obscure parts of the gestures. The session cannot resolve whether selection, displayed state, or playback and clipboard retrieval account for the mismatch. |
| Corrections | Use the repository's [reporting procedure](../../SECURITY.md). Include the case and disputed observation without posting private data. |

The player verifies the reconstructed MP4 against its published SHA-256. Captions and time labels were added for review. The public audio matches the blurred edit byte for byte. The two private uploads have distinct audio encodings.

The evidence identifier predates public numbering. GitHub's commit history records the actual publication time. [Public file checksums](SHA256SUMS.txt) identify this edition.

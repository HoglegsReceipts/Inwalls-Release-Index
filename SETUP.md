# Publish the index

1. Put the contents of this folder at the root of a new GitHub repository on main, including .github/workflows. The suggested name is Inwalls-Release-Index. Keep unpublished evidence out of this repository. All calendar titles are public when deployed.
2. In Settings → Pages choose Deploy from a branch, main, root. Use the resulting Pages URL as the repository website. For a custom domain, update home in refresh.py.
3. Run Refresh release calendar from Actions once. It uses the GitHub repository name to build the README link. The workflow needs permission to commit README.md on main. If direct writes are disabled, run refresh.py with Python 3.11+ locally and commit the output via your normal review process. Scheduled runs may be delayed.
4. Edit the schedule JSON inside index.html. Use UTC dates ending in Z. Ten in the morning Chicago time is 16:00 UTC before March 14, 2027 and 15:00 UTC after the change. Set url to the full GitHub link only after publication. A blank link never exposes a draft. Reload open tabs after changing the file.
5. Check the live page, pin the index to your profile and link each new repository back to it.

Open index.html directly to preview locally. The clock uses the viewer’s device time. It advances automatically, even with the page open. The README snapshot refreshes daily and after Thursday release times. No workflow creates case repositories, publishes research, or sends announcements.

## Before linking a release

- Review the current platform rules linked in the index. Confirm permission to publish each third-party item, including recordings, screenshots and software assets. Keep material with unresolved rights private.
- Build a clean public copy outside the private evidence repository. Do not commit originals and then delete them. Inspect the entire public history, branches, tags, downloads, releases, logs and generated site.
- Review names, contact information, faces, voices, account and device IDs, paths, keys, tokens, cookies, links and QR codes. Check every frame, audio track, caption, thumbnail, PDF text layer, attachment, archive and metadata field. Reopen exports and try extracting text. A visual overlay alone may leave the original accessible.
- Mark removed content and state what readers can still verify. Separate direct observations from interpretation. Withhold risky details and review disclosure status. Add a specific risk notice to each affected README and describe a working contact method in SECURITY.md.
- Verify Issues is enabled and test the reporting path. Enable private vulnerability reporting where available. If sensitive material is exposed, stop distribution, revoke affected credentials promptly and follow GitHub’s sensitive-data removal process.
- If a release moves, update its timestamp in index.html before the target, regenerate README.md and synchronize announcements. Dates alone do not publish anything.

The publication notice lives in the aside with id publication in index.html. Keep the summary paragraphs and policy anchors in the existing format. Run python3 refresh.py and inspect both versions before committing. The script checks structure only. A human must review the evidence and current rules.

## Policy maintenance

Read PUBLICATION-POLICY.md and complete RELEASE-REVIEW.md for each public version. Recheck the source links at release time. Update the matching summaries in the index and policy document together. The README is generated from the short notice preceding the first details element and the nine source links. Ensure a real, monitored private follow-up route is available before launch. Keep sensitive review notes outside Git and away from Pages.

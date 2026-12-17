# AI safety papers

[Browse the current collection](https://radevsi.github.io/ai-safety-papers/) · [Open the archive](https://radevsi.github.io/ai-safety-papers/#archive)

A curated reading list on AI safety, starting with 28 papers from the [NeurIPS 2026 program](https://neurips.cc/Downloads/2026) and four reports. Each entry links to the paper, project page or conference slides and summarizes the finding. Expand a topic to see the research question and key terms.

## Source papers

[Browse the 28 full texts](papers/SOURCES.md) or [open the PDF folder](papers/). The index identifies NeurIPS-marked copies, arXiv versions and external sources. After cloning, run `python3 papers/download.py` to collect the preferred PDFs in `~/Downloads/ai-safety-papers` for personal reading. The script needs curl and verifies the files against the recorded SHA-256 checksums.

The site matches entries in [the source index](papers/sources.json) by their original URL. Moving a paper between Current and Archive preserves the PDF links and reading progress.

## Maintain the collection

[Edit papers.json on GitHub](https://github.com/Radevsi/ai-safety-papers/edit/main/papers.json) and find the title.

- **Archive a paper** by changing `"collection": "current"` to `"collection": "archive"`.
- **Restore a paper** by changing the value back to `"current"`.
- **Add a paper** by copying an entry in the relevant topic’s `papers` array, separating entries with a comma and changing the fields. Use a unique HTTPS source URL.
- **Recommend a starting point** by setting `"startHere": true`.

Commit the change to `main`. The website uses the same file for both collections. Collection membership reflects editorial interest and is independent of publication date and reading status.

The checkboxes save each reader’s progress locally in their browser, keyed by the source URL. They never commit anything to GitHub. All repository content, including the archive, is public.

## Run locally

Run `python3 -m http.server 8000` from the repository root and open [localhost](http://localhost:8000/). There are no build steps or package dependencies. GitHub Pages serves the root of `main`.

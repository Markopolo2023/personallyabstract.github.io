# personallyabstract.org

Personal site of Mark Eschbach II — built with Jekyll and hosted on GitHub Pages (builds automatically on push to `main`).

## Where things live
| What | File |
|---|---|
| Résumé content (Everything view and all tailored resumes) | `_data/resume.yml` |
| Tailored resume pages | `_resumes/*.md` (layout `_layouts/resume-track.html`) |
| Resume PDFs | `assets/resumes/`, built by `scripts/build-resume-pdfs.py` |
| Data/software portfolio cards | `_data/portfolio.yml` |
| Essays | `_writing/*.md` |
| Project write-ups | `_projects/*.md` (images in `assets/img/projects/<slug>/`) |
| Homepage / Epistemion page | `index.html`, `epistemion.html` |
| Styles (light + dark tokens at top) | `assets/css/main.css` |
| Nav, footer, `<head>` | `_includes/` |

Add an essay: create `_writing/my-new-essay.md` with front matter (`title`, `subtitle`, `description`, `date`, `category`, `tags`) and write Markdown.

## Preview locally (Docker)
```sh
docker run --rm -p 4000:4000 -v "$PWD":/srv/site -v pa-gems:/usr/local/bundle -w /srv/site \
  ruby:3.3 bash -c "bundle install && bundle exec jekyll serve --host 0.0.0.0"
# open http://localhost:4000
```

## Resume PDFs
Edit `_data/resume.yml`, then rebuild the PDFs with `bundle exec jekyll build && python3 scripts/build-resume-pdfs.py`
(needs Chrome). It prints each `/resume/<id>/` page to `assets/resumes/` and fails if a PDF is longer than its `max_pages`.
Commit the PDFs with the change.

To add a resume: add an entry to `resumes` in `_data/resume.yml`, tag items with its id, and add `_resumes/<id>.md`.

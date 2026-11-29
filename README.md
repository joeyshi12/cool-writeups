# cool-writeups

Personally written articles explaining technical concepts, published as a [Quarto](https://quarto.org) blog.

## Setup

1. Install the [Quarto CLI](https://quarto.org/docs/get-started/).
2. Set up Python for the notebooks:
   ```sh
   git submodule update --init
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

## Writing a post

Each post is a folder in `writeups/`, and the folder name becomes its URL (`/writeups/<folder>/`). The folder holds the post as either `index.ipynb` or `index.qmd`, plus any files it needs.

1. Create `writeups/<folder>/index.ipynb` and write it in JupyterLab (`jupyter lab`).
2. Start the notebook with a **raw** cell containing the post's front matter:
   ```yaml
   ---
   description: One-sentence summary shown in the post list.
   date: 2026-11-28
   categories: [math]
   ---
   ```
   The post title comes from the notebook's first `# Heading`. Add `draft: true` to keep a post off the site.
3. Run the notebook and save it.

For a post without code, write `writeups/<folder>/index.qmd` instead, with the same front matter plus a `title:` line.

New posts in `writeups/` appear on the site automatically. The author shown on every post is set in `writeups/_metadata.yml`.

## Previewing and building

```sh
quarto preview   # live preview that reloads when a notebook is saved
quarto render    # static site in _site/
```

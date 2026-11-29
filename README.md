# cool-writeups

Personally written articles explaining technical concepts, published as a [Quarto](https://quarto.org) blog.

## Setup

1. Install the [Quarto CLI](https://quarto.org/docs/get-started/).
2. Set up Python for the notebooks:
   ```sh
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

## Previewing and building

```sh
quarto preview   # live preview that reloads when a notebook is saved
quarto render    # static site in _site/
```

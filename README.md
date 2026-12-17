# dowen.me.uk

Ben Dowen's blog at [www.dowen.me.uk](https://www.dowen.me.uk). It's built with [Jekyll](https://jekyllrb.com) and the [Chirpy](https://github.com/cotes2020/jekyll-theme-chirpy) theme, edited with [TinaCMS](https://tina.io), and published by GitHub Pages when a change is merged to `main`.

## Run it

```
bundle install
bundle exec jekyll serve
```

## How it looks

The colours, cartoons and crisp dark mode switch match [www.fullsnacktester.com](https://www.fullsnacktester.com).

| To change | Edit |
| --- | --- |
| Colours and shapes | `assets/css/jekyll-theme-chirpy.scss` |
| Which cartoon a category gets | `_includes/cover.html` |
| The cartoons and avatar | `tools/draw.py`, then run `python3 tools/draw.py` |
| Stock photos hidden behind a cartoon | the `stock` list in `_layouts/post.html` |

Every card on the home page shows its category's cartoon. A post's hero image is shown inside the post, unless it's in the `stock` list. A new category gets one of the Testing cartoons until it has its own.

## Updating Chirpy

These files are copies of Chirpy 7.6.0's with small changes. Compare them with the new version when you update the theme:

- `_includes/head.html`: allows pinch to zoom, no web fonts, yellow browser bar
- `_includes/sidebar.html`: the crisp switch and the portfolio link
- `_layouts/home.html`: cartoons on the cards, and Ben peeking over them
- `_layouts/post.html`: the cartoon beside the title

`_plugins/accessible-names.rb` changes the finished pages, so check that its patterns still match too.

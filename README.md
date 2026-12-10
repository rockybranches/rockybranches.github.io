# rockybranches.github.io

Rocky Branches organizational website, built with [Hugo](https://gohugo.io) and the [PaperMod](https://github.com/adityatelange/hugo-PaperMod) theme.

## Development

```shell
hugo server --buildDrafts
```

## Build

```shell
hugo --minify
```

## Brand

The logo, icons and design tokens are inherited from [rb-brand](https://github.com/rockybranches/rb-brand), the single
source for Rocky Branches branding. Do not edit them here.

- `static/brand/` holds copies of the rb-brand files, served at `/brand/`. Refresh them with
  `scripts/sync-brand.sh <path to an rb-brand checkout>` (default `../rb-brand`).
- `assets/css/extended/rb-theme.css` maps the rb-brand token values onto PaperMod. If a token
  changes in rb-brand, update the matching value there.
- The header logo in `hugo.toml` and `layouts/partials/rb_mark.html` are inline copies of
  `logo/mark.svg`.
- Copy follows the writing rules in the rb-brand README.

## Images

Images in page content open in a full-size view when clicked, or when focused and opened with
Enter or Space. The alt text is shown as the caption, and a click anywhere, Esc or the Close
button closes the view. An image inside a link is left alone so
the link still works. To keep any other image out, add the attribute `data-no-zoom` to it or to
an element around it.

The markup and script are in `layouts/partials/image_lightbox.html` and the styles in
`assets/css/extended/image-lightbox.css`.

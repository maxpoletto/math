A collection of recreational math projects, mostly just toys, some of them fun with kids.

## Build

With Python 3, Node.js and npm installed, run the following from the
repository root and open <http://127.0.0.1:8000/>.

```sh
make build
python3 -m http.server --bind 127.0.0.1 --directory build/math 8000
```

The build recreates `build/math/` and compiles the Mandelbrot viewer and
its worker. The first build installs TypeScript with `npm ci`.

## Adding a page

Put the page and its assets in a new directory, for example
`spirals/index.html` and `spirals/spirals.js`. Link it from `index.html`.
The build discovers HTML, CSS, JavaScript, images, PDFs and web fonts
automatically, including files you haven't added to Git yet.

Use `doc/` or `docs/` for reference material you want to keep out of the
site. The build also skips hidden files and directories, symlinks,
`node_modules/` and `build/`.

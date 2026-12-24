# Integral Calculator Web

> **Integral Calculator Web is part of [Integral Studio](https://github.com/lpts1011/Integral-Calculator) now**, one program for the Mac and the [browser](https://lpts1011.github.io/Integral-Calculator/). Since version 2.0.0 everything new is there. This repository is kept as it was and does not change any more.
>
> Its versions are 1.8.0 to 1.9.4 in the [common numbering](https://github.com/lpts1011/Integral-Calculator/blob/main/docs/VERSIONS.md), with [their releases](https://github.com/lpts1011/Integral-Calculator/releases/tag/web-v9.4).

**[Open the calculator](https://lpts1011.github.io/Integral-Calculator-Web/)** · [Releases](https://github.com/lpts1011/Integral-Calculator-Web/releases) · [Desktop app](https://github.com/lpts1011/Integral-Calculator)

[![Web checks and deployment](https://github.com/lpts1011/Integral-Calculator-Web/actions/workflows/pages.yml/badge.svg?branch=main)](https://github.com/lpts1011/Integral-Calculator-Web/actions/workflows/pages.yml)

**v9.4 · Expert Edition** calculates definite, indefinite and improper integrals in your browser. Pyodide runs the Python engine on your device. The site serves its own computation libraries and fonts.

![The calculator in a browser with the integral of a·x·e^(−x) from 0 to 4: a slider for a, the exact result, the graph and the worked steps](docs/images/web-calculator.png)

It works on a phone as well, with nothing to install:

<img src="docs/images/web-phone.png" alt="The calculator on a phone with the integral of sin²(x) from 0 to π, its exact result π/2 and the analysis" width="300">

## Try it

1. Wait for **Ready**, or enter a calculation while Python loads.
2. Type `x^2` with limits `0` and `1`, then choose **Calculate**. The result is 1/3, with steps and a graph.
3. Leave both limits blank for an antiderivative. Use `inf` for infinity, or enter `a*x` and set the value of `a` in the row that appears. Change the letter after **d** to integrate over it.

**More options** lets you select SymPy or Rubi rules, compare their checked answers, or compare numerical methods. Set Δx for fixed-step methods and inspect the panels on the graph. The steps pane shows analysis, explanations and alternative methods when available. For offline use, run a calculation with a graph while connected and let the initial downloads finish. You can add the page to your phone's Home Screen.

The [desktop app](https://github.com/lpts1011/Integral-Calculator) includes History and area animations. It has its own releases and issue tracker.

## Build locally

Use Python 3.13 and Node.js 20 or later. Run these commands from the repository root.

```sh
python3 web/build.py --out web/dist
python3 web/tests/serve.py --port 8765
```

Open http://127.0.0.1:8765/. The first build fetches Pyodide and checks the files against `web/pyodide.lock.json`. Subsequent builds reuse `web/.pyodide-cache/`. The complete static site is in `web/dist/`.

## Test and release

[CONTRIBUTING.md](CONTRIBUTING.md) covers checks, releases and deployment. See [CHANGELOG.md](CHANGELOG.md) for release history. The browser interface, calculation engine, tests and dependency locks all live in this repository.

## License

[MIT](LICENSE). See [LICENSES](LICENSES) for third-party notices.

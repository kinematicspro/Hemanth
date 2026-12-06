# V Hemanth’s engineering portfolio

A light, responsive multi-page site for hardware, robotics and sensing projects. The assembled site is in `dist/`. Each project has its own HTML document, title and direct URL. The résumé is linked from About.

## Run locally

Extract the entire folder. From inside it, run:

```sh
python -m http.server 8000 --directory dist
```

Open http://localhost:8000. On Windows, use `py` instead of `python` if needed. The site has no required npm dependencies or build step. Use HTTP for local testing, or HTTPS when hosting. You can also open `dist/index.html` directly for basic browsing; web workers need a served origin.

## Edit the portfolio

- `src/profile.json` contains the seven project records, engineering questions, workflows and biographical facts.
- `src/hero.html` and `src/chat.html` contain reusable layout fragments.
- `build.py` generates the four main pages, seven detail pages and the browser knowledge file from these sources. Run `python build.py` after changing them.
- `dist/style.css`, `site.js`, `orbit.js`, `contact.js` and `model-worker.js` are directly editable browser assets. Project illustrations are in `dist/art/`. The downloadable résumé is `dist/Hemanth-Resume.pdf`.
- Host the contents of `dist/` on a static HTTPS web host. Keep the `projects/` and `art/` subfolders intact. Links are relative and support hosting under a subdirectory. The original Sites hosting manifest is included in `.openai/hosting.json`; when creating a different Site, use its own project ID.

## How Orbit answers

Orbit uses the current project, a six-turn tab-local history and the portfolio records. The immediate portfolio guide supports follow-ups, comparisons, project recommendations and plain-language explanations. Project links accompany its answers. An animated thinking indicator respects the device’s reduced-motion setting.

Where an English browser language model is already installed and available through the Prompt API, Orbit uses it to compose replies. Elsewhere, visitors may choose **Enable on-device AI** to download the quantized Qwen2.5-0.5B-Instruct language model. Transformers.js 3.7.3 loads it in a WebAssembly worker. Model files and runtime assets are fetched on demand from Hugging Face and jsDelivr and are separate from this ZIP. The initial download is several hundred MB. Memory, browser capabilities, content policies and network access affect availability and speed. The built-in guide works during download and if inference fails. Conversations are stored in sessionStorage for this tab. No model API key is required.

If deploying under a custom Content Security Policy, allow the worker, WebAssembly execution and the model/runtime download origins. The guide remains available offline once the static assets are available locally.

## Enquiry forms

The three enquiry forms use FormSubmit to send to the address configured in `dist/contact.js`. A first submission triggers the provider’s confirmation email. Confirm inbox ownership before relying on delivery. The UI reports submission errors and offers a populated email-app fallback. If changing the public contact address, also update the footer and Orbit’s contact answers.

## Rebuild and check

```sh
python build.py
python verify.py
```

The checks cover all eleven pages, local links and assets, project routing, and placement of the résumé link.

## Adding a case study or blog post

Add an object to `src/writing/entries.json`, copying the existing entry as a template. Set its type to `Case study` or `Blog post`. Give it a unique, lowercase hyphenated slug. Put its cover image in `dist/art/` and supply descriptive alt text.

Write the article in `src/writing/<slug>.html` as an HTML fragment. A heading such as `<h2 id="findings">Findings</h2>` also creates a table-of-contents link. The manifest order determines the collection order. Run `python3 build.py` and `python3 verify.py` from the project folder, then deploy the updated site. To preview the export locally, run `python3 -m http.server 8000 --directory dist` and open http://localhost:8000.

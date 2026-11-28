<!-- Tier 3, art-directed (docs/design/adr-readme-design-language.md). Bands come from gen/title_cards.py.
The STATS, ACTIVITY, REPOS, UPSTREAM and UPSTREAM_CAPTION blocks are rewritten daily by gen/stats_cards.py: change the generator, not the block. -->

<a href="./assets/bands/film.webp" title="Play the uncut 15.7-second film">
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/bands/hero-still.webp">
  <img src="./assets/bands/hero.webp" width="100%" alt="Fawwaz Lawal, above a blinking prompt cursor. In a band of glowing 0 and 1 glyphs, a netrunner with a silver-lavender bob looks back at the viewer, then turns and heads into a corridor of code. Opens the uncut film.">
</picture>
</a>

# Fawwaz Lawal

what we coding today

<!-- STATS:START -->
<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/stats-light.svg">
  <img src="./assets/stats.svg" width="100%" alt="System status, synced 2026-11-28: 9,610 contributions in the past year, 8,628 of them in private repositories, 33 upstream pull requests, 7 merged.">
</picture>
<!-- STATS:END -->

<a href="https://github.com/FawwazLawal/hellogitty"><code>PUBLIC</code> <b>FawwazLawal/hellogitty</b></a> · <sub>Go · SQLite · the local dashboard behind the ops log, one <code>go install</code> away</sub>

<!-- REPOS:START -->
<p align="center">
<a href="https://github.com/FawwazLawal/hellogitty"><img src="./assets/repos/hellogitty.svg" width="49%" alt="hellogitty: GitHub repository health dashboard"></a>
</p>
<!-- REPOS:END -->

<sub><code>PUBLIC</code> one click to check · <code>GENERATED</code> written daily from GitHub's API by a script in this repository, and dated · <code>SHOWN</code> a screenshot · <code>STATED</code> my word, dated where it changes</sub>

### 00 · Ops log: my pull requests and issues in other people's projects

<code>GENERATED</code> <sub>rebuilt daily from GitHub's API ·</sub> <code>PUBLIC</code> <sub>each row opens the pull request or issue and its history so far</sub>

**I send fixes upstream, most often to the XRP Ledger and Xahau: their servers, the Java and
Python client libraries, the XRPL Explorer and the docs. Beyond that: security tooling (OpenCTI,
MISP, Coraza), impeccable (the design tool I use most), XcodeGen, Meshtastic's web client,
and Go's `go test` help text.** Open means open: the state column
comes from GitHub, not from me. A `REPORTED` row is an issue I opened for the maintainers to act on.

<!-- UPSTREAM:START -->
| State | Pull request |
|---|---|
| `MERGED` | [fix: stop macOS text replacement rewriting multiline settings fields](https://github.com/OrcaSlicer/OrcaSlicer/pull/17976)<br><sub>OrcaSlicer/OrcaSlicer #17976 · opened 2026-11-28 · merged 2026-11-28</sub> |
| `MERGED` | [fix(ui): align info icons in CSV and JSON mapper forms (#19622)](https://github.com/OpenCTI-Platform/opencti/pull/19663)<br><sub>OpenCTI-Platform/opencti #19663 · opened 2026-11-05 · merged 2026-11-18</sub> |
| `MERGED` | [audit: add RTL checks to Responsive Design dimension](https://github.com/pbakaus/impeccable/pull/1114)<br><sub>pbakaus/impeccable #1114 · opened 2026-10-22 · merged 2026-11-09</sub> |
| `MERGED` | [fix: correct 2-byte variable-length decode formula in BinaryParser](https://github.com/XRPLF/xrpl4j/pull/858)<br><sub>XRPLF/xrpl4j #858 · opened 2026-10-26 · merged 2026-11-04</sub> |
| `MERGED` | [fix(ui): align info icon tooltips in user creation form (#19017)](https://github.com/OpenCTI-Platform/opencti/pull/19108)<br><sub>OpenCTI-Platform/opencti #19108 · opened 2026-10-19 · merged 2026-11-04</sub> |
| `MERGED` | [fix(ui): fix SMTP configuration margin and empty value display (#18931)](https://github.com/OpenCTI-Platform/opencti/pull/19110)<br><sub>OpenCTI-Platform/opencti #19110 · opened 2026-10-20 · merged 2026-10-23</sub> |
| `MERGED` | [Add Arabic-script specifics to hardening reference (#1009)](https://github.com/pbakaus/impeccable/pull/1084)<br><sub>pbakaus/impeccable #1084 · opened 2026-10-19 · merged 2026-10-21</sub> |
| `OPEN` | [FIX: All Plates Stats missing when a plate has only unprintable objects](https://github.com/bambulab/BambuStudio/pull/13385)<br><sub>bambulab/BambuStudio #13385 · opened 2026-11-28</sub> |
| `OPEN` | [refactor: Pass TMTransaction by pointer in Overlay::relay](https://github.com/XRPLF/rippled/pull/8731)<br><sub>XRPLF/rippled #8731 · opened 2026-11-17</sub> |
| `OPEN` | [fix!: throw IllegalArgumentException for reserved VL first byte and encode overflow](https://github.com/XRPLF/xrpl4j/pull/882)<br><sub>XRPLF/xrpl4j #882 · opened 2026-11-18</sub> |

<details>
<summary>Page 2 - pull requests 11 to 20</summary>

| State | Pull request |
|---|---|
| `OPEN` | [fix: add missing f-string prefix to five binary codec error messages](https://github.com/XRPLF/xrpl-py/pull/1082)<br><sub>XRPLF/xrpl-py #1082 · opened 2026-11-12</sub> |
| `OPEN` | [feat: Add Wallet.from\_mnemonic() for BIP39 mnemonic-derived wallets](https://github.com/XRPLF/xrpl-py/pull/1069)<br><sub>XRPLF/xrpl-py #1069 · opened 2026-10-26</sub> |
| `OPEN` | [fix: fail fast on truncated input in BinaryParser.read(int)](https://github.com/XRPLF/xrpl4j/pull/881)<br><sub>XRPLF/xrpl4j #881 · opened 2026-11-11</sub> |
| `OPEN` | [fix: Use underscore in getobject\_Fetch\_Pack\_get category name](https://github.com/XRPLF/rippled/pull/8720)<br><sub>XRPLF/rippled #8720 · opened 2026-11-12</sub> |
| `OPEN` | [cmd/go: clarify test cache behavior for file metadata](https://github.com/golang/go/pull/82377)<br><sub>golang/go #82377 · opened 2026-10-20</sub> |
| `OPEN` | [docs: document skip/skipAfter limitations under multiphase evaluation (#804)](https://github.com/corazawaf/coraza/pull/1785)<br><sub>corazawaf/coraza #1785 · opened 2026-10-19</sub> |
| `OPEN` | [refactor: Move generateBlindingFactor() from protocol to test utilities](https://github.com/XRPLF/rippled/pull/8644)<br><sub>XRPLF/rippled #8644 · opened 2026-10-27</sub> |
| `OPEN` | [Enforce the 128 KB emoji size limit in slack-gif-creator validate\_gif](https://github.com/anthropics/skills/pull/2174)<br><sub>anthropics/skills #2174 · opened 2026-11-10</sub> |
| `OPEN` | [fix: Show the Payment Channels row on the account page](https://github.com/ripple/explorer/pull/1386)<br><sub>ripple/explorer #1386 · opened 2026-11-08</sub> |
| `OPEN` | [Fix broken links in XLS-85 and XLS-82 feature pages](https://github.com/ripple/opensource.ripple.com/pull/242)<br><sub>ripple/opensource.ripple.com #242 · opened 2026-10-26</sub> |

</details>

<details>
<summary>Page 3 - pull requests 21 to 30</summary>

| State | Pull request |
|---|---|
| `OPEN` | [fix: reset UNLReport ActiveValidators when the first report is VL-only](https://github.com/Xahau/xahaud/pull/928)<br><sub>Xahau/xahaud #928 · opened 2026-10-28</sub> |
| `OPEN` | [fix: Handle URIToken in account\_lines marker lookup](https://github.com/Xahau/xahaud/pull/925)<br><sub>Xahau/xahaud #925 · opened 2026-10-27</sub> |
| `OPEN` | [fix: use deterministic parentCloseTime for ClaimReward sfRewardTime](https://github.com/Xahau/xahaud/pull/927)<br><sub>Xahau/xahaud #927 · opened 2026-10-28</sub> |
| `OPEN` | [fix: remove misleading getDefaultRipple() from TrustLine and account\_lines](https://github.com/Xahau/xahaud/pull/926)<br><sub>Xahau/xahaud #926 · opened 2026-10-27</sub> |
| `OPEN` | [fix: Skip fee subtraction for sponsor-paid escrow transactions](https://github.com/ripple/explorer/pull/1383)<br><sub>ripple/explorer #1383 · opened 2026-10-26</sub> |
| `OPEN` | [fix: \[api\] return proper REST response from auth key pin endpoint](https://github.com/MISP/MISP/pull/11222)<br><sub>MISP/MISP #11222 · opened 2026-10-20</sub> |
| `OPEN` | [fix: guard against duplicate-id responses in WebSocket handler](https://github.com/XRPLF/xrpl-py/pull/1070)<br><sub>XRPLF/xrpl-py #1070 · opened 2026-10-27</sub> |
| `CLOSED` | [Warn on unrecognized keys in target dictionaries](https://github.com/yonaskolb/XcodeGen/pull/1660)<br><sub>yonaskolb/XcodeGen #1660 · opened 2026-10-23 · closed without merging</sub> |
| `CLOSED` | [feat(chat): auto-favorite nodes on direct message](https://github.com/meshtastic/web/pull/1491)<br><sub>meshtastic/web #1491 · opened 2026-10-27 · closed without merging</sub> |
| `CLOSED` | [fix(ui): separate indicator list column values in the Knowledge tab (#18163)](https://github.com/OpenCTI-Platform/opencti/pull/19154)<br><sub>OpenCTI-Platform/opencti #19154 · opened 2026-10-21 · closed without merging</sub> |

</details>

<details>
<summary>Page 4 - pull requests 31 to 33</summary>

| State | Pull request |
|---|---|
| `CLOSED` | [fix: Skip marker transaction in accountTxPage instead of dropping it](https://github.com/Xahau/xahaud/pull/920)<br><sub>Xahau/xahaud #920 · opened 2026-10-26 · closed without merging</sub> |
| `CLOSED` | [test: port PySpark Catalog.listFunctions doctest](https://github.com/lakehq/sail/pull/2821)<br><sub>lakehq/sail #2821 · opened 2026-10-21 · closed without merging</sub> |
| `CLOSED` | [Fix Accept-Encoding quality parameter handling for gzip](https://github.com/hapifhir/hapi-fhir/pull/8530)<br><sub>hapifhir/hapi-fhir #8530 · opened 2026-10-20 · closed without merging</sub> |

</details>

| State | Issue |
|---|---|
| `REPORTED` | [Selector / MultiSelector: empty-search message inside \`role="listbox"\` fails axe \`aria-required-children\` (critical)](https://github.com/meta/astryx/issues/13842)<br><sub>meta/astryx #13842 · opened 2026-11-26 · closed 2026-11-27 as completed · fix PR #12087 merged</sub> |
| `REPORTED` | [BinaryParser.readFieldHeader throws java.lang.Error for out-of-range type\_code and field\_code](https://github.com/XRPLF/xrpl4j/issues/883)<br><sub>XRPLF/xrpl4j #883 · opened 2026-11-25 · open</sub> |
| `REPORTED` | [\[Feature\] audit: flag physical CSS properties on RTL pages](https://github.com/pbakaus/impeccable/issues/1113)<br><sub>pbakaus/impeccable #1113 · opened 2026-10-22 · closed 2026-11-09 as completed · fix PR #1114 merged</sub> |
| `REPORTED` | [CI example runs \`--lint\` on an unformatted codebase (exits 1 on first run)](https://github.com/nicklockwood/SwiftFormat/issues/2782)<br><sub>nicklockwood/SwiftFormat #2782 · opened 2026-10-19 · closed 2026-10-23 as not planned · fix PR #2783 closed without merging</sub> |
| `REPORTED` | [\`--help\` omits \`context\` and other routed commands while listing \`telemetry\`](https://github.com/pbakaus/impeccable/issues/1085)<br><sub>pbakaus/impeccable #1085 · opened 2026-10-19 · closed 2026-10-20 as not planned</sub> |
<!-- UPSTREAM:END -->

<details>
<summary><b>Field notes: what each change does</b></summary>

- **impeccable** · [Add Arabic-script specifics to hardening reference](https://github.com/pbakaus/impeccable/pull/1084). Merged: the hardening guide now covers Arabic-script text: keep zero-width non-joiners, handle the Persian and Arabic forms of Yeh and Kaf, and format digits and calendars by locale.
- **impeccable** · [audit: add RTL checks to Responsive Design dimension](https://github.com/pbakaus/impeccable/pull/1114). Merged: the audit's responsive score now includes right-to-left checks: on pages declared RTL, physical CSS such as `margin-left` becomes something to verify in the render, with the cases where it is still correct.
- **Go** · [`cmd/go`: clarify test cache behavior for file metadata](https://github.com/golang/go/pull/82377). Documents that, for files a test opens, the test cache checks size and modification time, not content.
- **XcodeGen** · [Warn on unrecognized keys in target dictionaries](https://github.com/yonaskolb/XcodeGen/pull/1660). Warns about a mistyped target key, such as `resources` for `sources`, instead of ignoring it.
- **Coraza** · [Document skip/skipAfter limitations under multiphase evaluation](https://github.com/corazawaf/coraza/pull/1785). Documents how `skip`, `skipAfter` and `allow` can leave a variable uninspected in the firewall's multiphase mode.
- **MISP** · [Return proper REST response from auth key pin endpoint](https://github.com/MISP/MISP/pull/11222). Makes the endpoint answer API callers with JSON instead of a browser flash message.
- **OpenCTI** · [Fix SMTP configuration margin and empty value display](https://github.com/OpenCTI-Platform/opencti/pull/19110). Merged: an empty setting shows the platform's plain dash instead of a dash in a chip.
- **OpenCTI** · [Align info icon tooltips in user creation form](https://github.com/OpenCTI-Platform/opencti/pull/19108). Merged: on the user creation form the info icons now sit level with their labels, 4px from the text; on the Confidences tab the icon now sits level with its label; in the user sidebar the icons, which sat flush against their text, are now 4px from it.
- **xrpl4j** · [Correct 2-byte variable-length decode formula in BinaryParser](https://github.com/XRPLF/xrpl4j/pull/858). Merged: the Java library's binary codec now decodes field lengths of 193 to 12,480 bytes correctly, which it had been reading 12,242 too low.

</details>

<!-- UPSTREAM_CAPTION:START -->
<sub><code>GENERATED</code> 2026-11-28 from GitHub's API by <a href="./gen/stats_cards.py">gen/stats_cards.py</a>: 7 merged · 20 open · 6 closed without merging. Practice repositories are left out. Go merges through Gerrit, so a Go pull request counts as merged when Gerrit's bot says so. If a daily run fails, this date stops moving.</sub>
<!-- UPSTREAM_CAPTION:END -->

---

<a href="https://github.com/FawwazLawal/hellogitty">
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/bands/chapter-01-hellogitty-still.webp">
  <img src="./assets/bands/chapter-01-hellogitty.webp" width="100%" alt="Chapter 01 of 05, HelloGitty. She runs on through an archway of glyphs. Opens the HelloGitty repository.">
</picture>
</a>

### 01 · HelloGitty: the public tool behind the log

<code>PUBLIC</code> **[FawwazLawal/hellogitty](https://github.com/FawwazLawal/hellogitty)**<br>
<sub>Go · SQLite · Special Licence · <a href="https://github.com/FawwazLawal/hellogitty/releases/latest">v0.2.0 (43)</a>, tag <code>v0.2.43</code>, released 2026-11-07</sub>

**HelloGitty is a local dashboard for open-source work: every pull request and issue you have
out on GitHub, sorted by whose move it is, beside the health of the projects you follow.** I
built it to run the work in the ops log, and it's the one project on this page you can install
and check for yourself. It polls GitHub hourly into SQLite and serves a self-contained page on `localhost`: no build
step, no CDN, and it works offline.

<img src="./assets/work/hellogitty-split.webp" width="100%" alt="HelloGitty on localhost, split on a diagonal: dark mode on the left, light mode on the right, each half labelled on a tab above it. Counts from 2026-11-10. The top tiles read 9 needs you, 18 open pull requests, 84 repositories and 4,209 API calls left this hour. The pipeline panel counts 26 opened, 18 open, 5 merged and 3 closed, a 62 percent merge rate. Your work lists 9 items that need you; the four in view are your move: two xrpl-py pull requests whose branches are behind main, a Meshtastic web pull request failing its Vercel check, and a rippled pull request behind develop. The tracked repositories table shows corazawaf/coraza, golang/go, hapifhir/hapi-fhir, lakehq/sail, meshery/meshery, MISP/MISP and OpenCTI-Platform/opencti, all passing the gate. Conversations reads: no conversations need you right now.">
<p align="center"><sub><i>My own instance, a dev build labelled v0.2.0 (41), in both of its themes. Its pipeline counts, from 2026-11-10: 26 opened, 18 open, 5 merged, 3 closed.</i></sub></p>

```sh
go install github.com/FawwazLawal/hellogitty/cmd/hellogitty@latest
```

**Status:** public; needs Go 1.26+ and a GitHub token ([quick start](https://github.com/FawwazLawal/hellogitty#quick-start)).
Proven: it runs, and its tests run before every tagged release ([workflow](https://github.com/FawwazLawal/hellogitty/blob/main/.github/workflows/release.yml)).
Not yet shown: anyone using it but me.

---

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/bands/chapter-02-restricted-still.webp">
  <img src="./assets/bands/chapter-02-restricted.webp" width="100%" alt="Chapter 02 of 05, Restricted. A retinal scanner sweeps red across her visor and ACCESS DENIED flashes in magenta neon.">
</picture>

### 02 · Restricted: two private projects

<code>SHOWN</code> <sub>screenshots ·</sub> <code>STATED</code> <sub>descriptions and figures, dated · source private</sub>

<!-- ACTIVITY:START -->
<code>GENERATED</code> 2026-11-28 from GitHub's API: **8,628 of my 9,610** contributions in the past year were in private repositories.
<!-- ACTIVITY:END -->

<details>
<summary><b>Open the two private projects</b> · Fisher (iPhone, Internet Archive audio) and Domain Dispatch (macOS, field operations)</summary>

The source is private, so this chapter shows the apps and marks every number as my word.
GitHub counts the work without showing it, as the figure above.

### Fisher: the Internet Archive's audio as a music app

<code>SHOWN</code> <sub>iPhone app · Swift · SwiftUI · Go backend · in development</sub>

An iPhone app and Go backend that make audio hosted on the Internet Archive feel like a music
app: mixes built by stated rules, a home feed that learns from listening on the device, and a
note on each recording's history.

<img src="./assets/work/fisher.webp" width="100%" alt="Three iPhone screens from Fisher. Home shows generated Popular Mixes with mosaic covers and a Trending Now row. The Hip Hop Essentials playlist shows its mosaic cover and track list. The player shows a Dr. Dre recording with an About this recording note.">

**Status:** in development, not in any app store; <code>STATED</code> 629 commits as of
2026-10-16. Pictured: the iPhone app.

### Domain Dispatch: field operations where the network drops

<code>SHOWN</code> <sub>macOS app · Swift · SwiftUI · Vapor · Kotlin · alpha</sub>

One live map for teams working where connectivity ends: drones, vehicles, traffic cameras,
aircraft, weather and mesh radios, with mission planning and dispatch. Offline-first: map
packs, a sync queue that drains on reconnect, and a status bar that says what is connected.
It speaks Cursor-on-Target over an embedded TAK relay, MQTT and HLS.

<img src="./assets/work/domain-dispatch-map.webp" width="100%" alt="Domain Dispatch live map on macOS: a public traffic camera feed open beside the operator's own entities on a blurred satellite map, a status bar reporting a camera source unavailable and no devices connected, and a sidebar running from Live Map to Offline Maps.">
<p align="center"><sub><i>The basemap is blurred, and the camera's agency badge and state obscured, because the console is pointed at a real place.</i></sub></p>

**The failure worth designing for is the invisible one.** An elevation lookup cached network
failures as "no data", so an operator could plan offline, reconnect, and never get the terrain
warning back. The fix separates *checking* from *could not check* from *no conflict*: an absent
answer that renders as "clear" fails in the dangerous direction. The lookup also sends planned
coordinates to a third party, so it is opt-in.

**Status:** alpha; <code>STATED</code> v0.193.0-alpha as of 2026-10-16. Pictured: the macOS
app; the iOS app, Vapor service and Android companion are not. No claim of field use.

<details>
<summary><b>Declassify the repository figures</b> · <code>STATED</code> 2026-10-16</summary>

| Domain Dispatch, private repository | Count |
|---|--:|
| Commits | 1,497 |
| Tests | about 3,600 |
| Automated quality gates | 44 |
| Self-tests that prove a gate fails when it should | 27 |

<sub>Counted from the private repository on 2026-10-16. No counting method is published, so read these as my record.</sub>

</details>

</details>

---

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/bands/chapter-03-systems-still.webp">
  <img src="./assets/bands/chapter-03-systems.webp" width="100%" alt="Chapter 03 of 05, Systems. She works at a curved holographic terminal surrounded by floating code panels.">
</picture>

### 03 · Systems: how I work

<code>STATED</code> <sub>from my own build notes ·</sub> <code>PUBLIC</code> <sub>one pull request and one command you can run</sub>

<details>
<summary><b>Open: five habits, with one public trace</b></summary>

**A check that cannot go red is not a check.** A mutation test of mine passed a test that
never ran against the mutant: `go test` without `-count=1` can replay a cached result. I now
watch a check fail against the broken state before I trust it to pass.
[My Go pull request](https://github.com/golang/go/pull/82377) is the public trace.

**Detectors stop defect classes. Rules do not.** Of thirteen recurring defect classes in my
build process, the only two that stopped were stopped by an automated check. I build the
detector first.

**Replace the proxy with the act.** `git check-ignore -v` exits 0 even for a file a negated
rule keeps; `git add --dry-run` is the operation itself:

```console
$ git check-ignore -v keep.log; echo "exit $?"
.gitignore:2:!keep.log	keep.log
exit 0
$ git add --dry-run keep.log
add 'keep.log'
```

**Audit by computation, not by eye.** I checked a design system against WCAG AA by computing
every contrast ratio instead of trusting the documented ones. One token passed by 0.0008;
another failed outright and was unused, so I deleted it.

**Measure before you claim.** "It builds" means it ran just now and exited 0. Reading is a
hypothesis, running is a finding, and I say which one I have.

### Working with agents

My day-to-day development runs through roughly thirty specialised Claude Code agents:
builders, QA, composition review, release. The agents were the easy part. The work was
building the instruments that keep them honest: detection for two agents about to write the
same file, for gates that cannot fail, and for records claiming more certainty than they have.

</details>

---

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/bands/chapter-04-toolkit-still.webp">
  <img src="./assets/bands/chapter-04-toolkit.webp" width="100%" alt="Chapter 04 of 05, Toolkit. A gloved hand pulls holographic tools out of the air in cyan and violet.">
</picture>

### 04 · Toolkit: what I work with

<code>STATED</code> <sub>my list; Go, Python, Swift and GitHub Actions can be read in the public code linked above.</sub>

<details>
<summary><b>Open: languages, platforms, delivery, background</b></summary>

- **Languages:** Go · Swift · Python · Kotlin
- **Apple:** SwiftUI · Xcode
- **Delivery:** Docker · GitHub Actions
- **XRP Ledger and Xahau projects I contribute to:** rippled · xahaud · xrpl4j · xrpl-py · XRPL Explorer (server, client library, explorer and documentation fixes)
- **Security tools I contribute to:** OpenCTI · MISP · Coraza (interface, API and documentation fixes)
- **Background:** B.S. Cybersecurity · B.S. Electrical Engineering (in progress)
- **Certifications:** Security+ · CySA+ · PenTest+ · Associate of ISC2

### How this page is built

Everything that moves or updates comes from a script in [gen/](./gen); only the source
footage, three Google Flow clips, is not committed. The [daily workflow](./.github/workflows/stats.yml)
refreshes the numbers and the ops log. Every band has a reduced-motion still.

```mermaid
flowchart TD
  F["Footage generated with Google Flow<br/>(not committed)"] --> A["gen/ascii_film.py<br/>every frame in 0/1 glyphs"]
  A --> T["gen/title_cards.py<br/>titles, cursor, loops, stills"]
  T --> B["Opening film and chapter bands"]
  S["App captures"] --> W["gen/work_shots.py<br/>framing, location blur"]
  W --> P["Screenshots"]
  G["GitHub's API"] --> C["gen/stats_cards.py<br/>daily at 06:17 UTC"]
  C --> L["Status panel, private count,<br/>ops log"]
```

</details>

---

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/bands/chapter-05-exit-still.webp">
  <img src="./assets/bands/chapter-05-exit.webp" width="100%" alt="Chapter 05 of 05, Exit. She walks a corridor of falling binary towards a white gateway and steps through into light.">
</picture>

### 05 · Exit: check the record

<code>PUBLIC</code> <sub>every link opens a public record</sub>

<details>
<summary><b>Open: four public records to walk out through</b></summary>

- **Run it.** [HelloGitty](https://github.com/FawwazLawal/hellogitty) installs with one `go install` and runs on your machine.
- **Follow it upstream.** [My pull requests to other people's projects](https://github.com/search?q=is%3Apr+is%3Apublic+author%3AFawwazLawal+-user%3AFawwazLawal&type=pullrequests&s=created&o=desc), live on GitHub, newest first, closed ones included.
- **Read the code.** My [public repositories, with forks hidden](https://github.com/FawwazLawal?tab=repositories&type=source).
- **Watch the whole shot.** [The uncut 15.7-second film](./assets/bands/film.webp) (4 MB); the top of the page runs a 4.7-second cut.

</details>

---

<p align="center"><code>&gt; end of transmission</code></p>

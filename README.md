<!-- Tier 3, art-directed (docs/design/adr-readme-design-language.md). The film comes from gen/title_cards.py.
The GLANCE, UPSTREAM and UPSTREAM_CAPTION blocks are rewritten daily by gen/stats_cards.py: change the generator, not the block. -->

# Fawwaz Lawal

**I fix correctness and reliability bugs in open-source software, from threat intelligence and ledger infrastructure to 3D printing and assistive communication.**

<!-- GLANCE:START -->
<code>GENERATED</code> 2027-01-02 · **19** pull requests merged in **7** projects I don't own, more than one in **4** of them. My goal is **200**.
<!-- GLANCE:END -->

<code>STATED</code> <sub>my North Star</sub>

If I had unlimited resources, I would send drones and humanoid robots to Mars to support humanity's exploration of the universe: to find what humanity can become, to find purpose, and to find God in the universe. My two wishes for technology: that AI and robotics take us outward, and that AI makes humanity healthier so we live long enough to see it. Everything I build now should be a step on that road.

<sub><code>PUBLIC</code> one click to check · <code>GENERATED</code> written daily from GitHub's API by a script in this repository, and dated · <code>STATED</code> my word, dated where it changes</sub>

---

### Where the work goes

| Project | What I changed |
|---|---|
| **[OpenCTI](https://github.com/OpenCTI-Platform/opencti)**<br>Threat intelligence platform. [France's cybersecurity agency](https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/news/cyber-threat-intelligence-tool-endorsed-anssi) helped develop it (2022 report). | [Imports with only warnings no longer count as failed](https://github.com/OpenCTI-Platform/opencti/pull/21331). Released. |
| **[xrpl4j](https://github.com/XRPLF/xrpl4j)**<br>Java library for apps on the XRP Ledger, a public blockchain. [Listed in its docs](https://xrpl.org/docs/references/client-libraries). | [Long fields are read at the right length](https://github.com/XRPLF/xrpl4j/pull/858). Released. |
| **[Xahau](https://github.com/Xahau/xahaud)**<br>Server software for Xahau, a public blockchain built on XRP Ledger technology. | [Every server will record the same reward time](https://github.com/Xahau/xahaud/pull/927). Merged; unreleased, off until validators vote. |
| **[OrcaSlicer](https://github.com/OrcaSlicer/OrcaSlicer)**<br>Turns 3D models into printer instructions. [Over 10 million release downloads](https://github.com/OrcaSlicer/OrcaSlicer/releases). | [Size correction works on fully painted models](https://github.com/OrcaSlicer/OrcaSlicer/pull/18065). Released. |
| **[Cboard](https://github.com/cboard-org/cboard)**<br>Helps people with speech and language impairments communicate. [Supported by UNICEF's Innovation Fund](https://www.unicef.org/innovation/stories/giving-every-child-voice-aac-technology). | [Two board screens share one safer loader](https://github.com/cboard-org/cboard/pull/2734). Merged; unreleased. |
| **[Impeccable](https://github.com/pbakaus/impeccable)**<br>Design checks for AI coding agents. [About 2 million npm downloads in the last month](https://www.npmjs.com/package/impeccable). | Guidance for [Arabic-script text](https://github.com/pbakaus/impeccable/pull/1084) and [right-to-left pages](https://github.com/pbakaus/impeccable/pull/1114). Released. |

<sub><code>PUBLIC</code> every change is linked. Counts read 2026-12-29; downloads are not people.</sub>

**Security report:** ARTEX, an open-source penetration testing tool, forwarded traffic to any destination for clients that sent no credentials to its recording proxy. [I reported it privately](https://github.com/BaaRai/ARTEX/security/advisories/GHSA-vcfv-5j6m-83fp). The maintainers published it on 2026-12-30, rated it moderate, and list it as fixed in v0.7.3.

### Five changes, up close

<details>
<summary><b>xrpl4j</b>: long fields were misread</summary>

The library read every field from 193 to 12,480 bytes long with a length 12,242 too low. [@RaymondSeven reported the bug and suggested the fix](https://github.com/XRPLF/xrpl4j/issues/805); [my change](https://github.com/XRPLF/xrpl4j/pull/858) is that one line in `BinaryParser`: reading now starts from the same offset that writing already used. @sappenin wrote most of the tests, then [checked the result](https://github.com/XRPLF/xrpl4j/pull/858#issuecomment-6585589308) against the specification and the XRP Ledger server: 34 of 34 pass, and 15 of them fail on the old code. Released in [v7.0.0](https://github.com/XRPLF/xrpl4j/releases/tag/v7.0.0) on 2026-12-17.

</details>

<details>
<summary><b>Xahau</b>: reward times could differ</summary>

When an account claims a reward, each server stores a time from the last ledger it has validated itself, so two servers could write different values. [@rippleitinnz found this by reading the code and proposed the fix](https://github.com/Xahau/xahaud/issues/870). [My change takes the time from the ledger being built](https://github.com/Xahau/xahaud/pull/927), which is the same for every server; it sits behind an amendment, and the old path is kept and tested. All 1,042 checks in the reward suite passed on my machine, and putting the old test times back made 18 fail. Merged on 2026-12-27, not released yet, and off until validators vote for it.

</details>

<details>
<summary><b>OrcaSlicer</b>: painted models, wrong size</summary>

A model painted all over in one filament still counted the filament underneath, which never prints; when the two shrink by different amounts, [size correction switched off, as @ergonomicmike-2 reported](https://github.com/OrcaSlicer/OrcaSlicer/issues/17906). @raistlin7447 pointed to a check that could be reused, from a fix by @gazi-faysal-jubayer; [I moved it into a shared function](https://github.com/OrcaSlicer/OrcaSlicer/pull/18065) and used it for shrinkage too. In the new test, a 20 mm cube came out at 20.00 mm without the fix, where 22.22 mm was needed to make up for the shrinkage. Released in [v2.5.4](https://github.com/OrcaSlicer/OrcaSlicer/releases/tag/v2.5.4), downloaded about 406,000 times by 2026-12-29.

</details>

<details>
<summary><b>OpenCTI</b>: warnings counted as failures</summary>

A scheduled import that only skipped a few items was logged as an error and counted as failed, so healthy runs looked broken in monitoring ([reported by @Powlinett](https://github.com/OpenCTI-Platform/opencti/issues/21191)). [The Python client now checks how serious the collected errors are](https://github.com/OpenCTI-Platform/opencti/pull/21331): warnings alone are logged as a warning, still reported, and no longer raise the failure count. Of six new test cases, five fail on the old code. Released in [7.261224.0](https://github.com/OpenCTI-Platform/opencti/releases/tag/7.261224.0) on 2026-12-24, the day after the merge.

</details>

<details>
<summary><b>Cboard</b>: two loaders, one weaker</summary>

Two screens loaded a person's boards through separate code, and one copy had no guard against late answers and no fallback when the server fails. [@RodriSanchez1 described this and proposed sharing the stronger one](https://github.com/cboard-org/cboard/issues/2447); [both screens now do](https://github.com/cboard-org/cboard/pull/2734), so a person's own saved boards still appear if the server is down. Six new tests, four of which fail on the old code; I did not try it by hand. Merged on 2026-12-23 and not released yet.

</details>

### Where this is going

<code>STATED</code> <sub>2026-12-29</sub>

The 200 merges are a milestone. The aim is to know a few codebases well, review other people's changes, and earn enough trust to help maintain one. I hold no maintainer role today; 10 issues in 4 projects [have been assigned to me](https://github.com/search?q=is%3Aissue+is%3Apublic+assignee%3AFawwazLawal+-user%3AFawwazLawal&type=issues). On Hugging Face: one [merged documentation fix on a Mistral model page](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602/discussions/52).

---

### Ops log: my pull requests and issues in other people's projects

<code>GENERATED</code> <sub>rebuilt daily from GitHub's API ·</sub> <code>PUBLIC</code> <sub>each row opens the pull request or issue and its history so far</sub>

**Most of this is for the XRP Ledger and Xahau: merged in the Java library, Xahau's server and Ripple's
open-source site; open in the XRP Ledger's servers, Python library, explorer, standards and docs. Beyond that, work has
merged in OpenCTI, OrcaSlicer, Impeccable and Cboard, and is open in MISP, Go, Core Lightning, Falco's
charts, BambuStudio and Anthropic's skills.** Open means open: the state column
comes from GitHub, not from me. A `REPORTED` row is an issue I opened for the maintainers to act on.

<!-- UPSTREAM:START -->
| State | Pull request |
|---|---|
| `MERGED` | [fix: use deterministic parentCloseTime for ClaimReward sfRewardTime](https://github.com/Xahau/xahaud/pull/927)<br><sub>Xahau/xahaud #927 · opened 2026-10-28 · merged 2026-12-27</sub> |
| `MERGED` | [fix(client-python): log a scheduled run that raised only warnings as a warning (#21191)](https://github.com/OpenCTI-Platform/opencti/pull/21331)<br><sub>OpenCTI-Platform/opencti #21331 · opened 2026-12-21 · merged 2026-12-23</sub> |
| `MERGED` | [refactor: share useBoardsFetcher with LoadBoardEditor](https://github.com/cboard-org/cboard/pull/2734)<br><sub>cboard-org/cboard #2734 · opened 2026-12-21 · merged 2026-12-23</sub> |
| `MERGED` | [feat: add Payment.deliverMax() for the DeliverMax field](https://github.com/XRPLF/xrpl4j/pull/948)<br><sub>XRPLF/xrpl4j #948 · opened 2026-12-21 · merged 2026-12-21</sub> |
| `MERGED` | [fix: map ParentBatchID and DeliveredAmount in TransactionMetadata](https://github.com/XRPLF/xrpl4j/pull/947)<br><sub>XRPLF/xrpl4j #947 · opened 2026-12-21 · merged 2026-12-21</sub> |
| `MERGED` | [fix: accept a hex issuer next to mpt\_issuance\_id in HopType](https://github.com/XRPLF/xrpl4j/pull/949)<br><sub>XRPLF/xrpl4j #949 · opened 2026-12-21 · merged 2026-12-21</sub> |
| `MERGED` | [fix(backend): iterate not-yet-handled relationships when restoring a cluster (#17347)](https://github.com/OpenCTI-Platform/opencti/pull/20988)<br><sub>OpenCTI-Platform/opencti #20988 · opened 2026-12-10 · merged 2026-12-16</sub> |
| `MERGED` | [fix!: throw IllegalArgumentException instead of Error in the binary codec](https://github.com/XRPLF/xrpl4j/pull/922)<br><sub>XRPLF/xrpl4j #922 · opened 2026-12-14 · merged 2026-12-15</sub> |
| `MERGED` | [fix: fail fast on truncated input in BinaryParser.read(int)](https://github.com/XRPLF/xrpl4j/pull/881)<br><sub>XRPLF/xrpl4j #881 · opened 2026-11-11 · merged 2026-12-09</sub> |
| `MERGED` | [Fix broken links in XLS-85 and XLS-82 feature pages](https://github.com/ripple/opensource.ripple.com/pull/242)<br><sub>ripple/opensource.ripple.com #242 · opened 2026-10-26 · merged 2026-12-08</sub> |

<details>
<summary>Page 2 - pull requests 11 to 20</summary>

| State | Pull request |
|---|---|
| `MERGED` | [fix!: throw IllegalArgumentException for reserved VL first byte and encode overflow](https://github.com/XRPLF/xrpl4j/pull/882)<br><sub>XRPLF/xrpl4j #882 · opened 2026-11-18 · merged 2026-12-07</sub> |
| `MERGED` | [fix: use filament shrinkage on models painted all over with one filament](https://github.com/OrcaSlicer/OrcaSlicer/pull/18065)<br><sub>OrcaSlicer/OrcaSlicer #18065 · opened 2026-12-01 · merged 2026-12-02</sub> |
| `MERGED` | [fix: stop macOS text replacement rewriting multiline settings fields](https://github.com/OrcaSlicer/OrcaSlicer/pull/17976)<br><sub>OrcaSlicer/OrcaSlicer #17976 · opened 2026-11-28 · merged 2026-11-28</sub> |
| `MERGED` | [fix(ui): align info icons in CSV and JSON mapper forms (#19622)](https://github.com/OpenCTI-Platform/opencti/pull/19663)<br><sub>OpenCTI-Platform/opencti #19663 · opened 2026-11-05 · merged 2026-11-18</sub> |
| `MERGED` | [audit: add RTL checks to Responsive Design dimension](https://github.com/pbakaus/impeccable/pull/1114)<br><sub>pbakaus/impeccable #1114 · opened 2026-10-22 · merged 2026-11-09</sub> |
| `MERGED` | [fix: correct 2-byte variable-length decode formula in BinaryParser](https://github.com/XRPLF/xrpl4j/pull/858)<br><sub>XRPLF/xrpl4j #858 · opened 2026-10-26 · merged 2026-11-04</sub> |
| `MERGED` | [fix(ui): align info icon tooltips in user creation form (#19017)](https://github.com/OpenCTI-Platform/opencti/pull/19108)<br><sub>OpenCTI-Platform/opencti #19108 · opened 2026-10-19 · merged 2026-11-04</sub> |
| `MERGED` | [fix(ui): fix SMTP configuration margin and empty value display (#18931)](https://github.com/OpenCTI-Platform/opencti/pull/19110)<br><sub>OpenCTI-Platform/opencti #19110 · opened 2026-10-20 · merged 2026-10-23</sub> |
| `MERGED` | [Add Arabic-script specifics to hardening reference (#1009)](https://github.com/pbakaus/impeccable/pull/1084)<br><sub>pbakaus/impeccable #1084 · opened 2026-10-19 · merged 2026-10-21</sub> |
| `OPEN` | [fix: reset UNLReport ActiveValidators when the first report is VL-only](https://github.com/Xahau/xahaud/pull/928)<br><sub>Xahau/xahaud #928 · opened 2026-10-28</sub> |

</details>

<details>
<summary>Page 3 - pull requests 21 to 30</summary>

| State | Pull request |
|---|---|
| `OPEN` | [fix: Keep ledger fields in \`ledger\_entry\` error responses](https://github.com/XRPLF/clio/pull/3353)<br><sub>XRPLF/clio #3353 · opened 2026-12-23</sub> |
| `OPEN` | [pyln-testing: read flags and length separately in GossipStore](https://github.com/ElementsProject/lightning/pull/9881)<br><sub>ElementsProject/lightning #9881 · opened 2026-12-28</sub> |
| `OPEN` | [fix: remove misleading getDefaultRipple() from TrustLine and account\_lines](https://github.com/Xahau/xahaud/pull/926)<br><sub>Xahau/xahaud #926 · opened 2026-10-27</sub> |
| `OPEN` | [feat(falco-talon)!: set a restricted container securityContext by default](https://github.com/falcosecurity/charts/pull/1107)<br><sub>falcosecurity/charts #1107 · opened 2026-12-28</sub> |
| `OPEN` | [fix: return an error for a stale marker in account\_namespace](https://github.com/Xahau/xahaud/pull/1025)<br><sub>Xahau/xahaud #1025 · opened 2026-12-28</sub> |
| `OPEN` | [fix: handle URIToken, Cron and Oracle in account\_lines marker lookup](https://github.com/Xahau/xahaud/pull/925)<br><sub>Xahau/xahaud #925 · opened 2026-10-27</sub> |
| `OPEN` | [Add the missing transaction types to the Deposit Authorization table](https://github.com/XRPLF/xrpl-dev-portal/pull/4205)<br><sub>XRPLF/xrpl-dev-portal #4205 · opened 2026-12-28</sub> |
| `OPEN` | [Wait for validation in two JavaScript code samples](https://github.com/XRPLF/xrpl-dev-portal/pull/4204)<br><sub>XRPLF/xrpl-dev-portal #4204 · opened 2026-12-28</sub> |
| `OPEN` | [fix: Always report the clawback and disallow-incoming flags in \`account\_info\`](https://github.com/XRPLF/clio/pull/3370)<br><sub>XRPLF/clio #3370 · opened 2026-12-28</sub> |
| `OPEN` | [feat: add EcDsaSignature.canonicalize for high-S signatures](https://github.com/XRPLF/xrpl4j/pull/958)<br><sub>XRPLF/xrpl4j #958 · opened 2026-12-26</sub> |

</details>

<details>
<summary>Page 4 - pull requests 31 to 40</summary>

| State | Pull request |
|---|---|
| `OPEN` | [fix(backend): restore a deleted entity that has a workflow or is in a PIR (#21164)](https://github.com/OpenCTI-Platform/opencti/pull/21423)<br><sub>OpenCTI-Platform/opencti #21423 · opened 2026-12-26</sub> |
| `OPEN` | [feat: add amount, destination and expiration to NfTokenMint](https://github.com/XRPLF/xrpl4j/pull/957)<br><sub>XRPLF/xrpl4j #957 · opened 2026-12-26</sub> |
| `OPEN` | [fix(frontend): keep tooltips closed when focus returns to their trigger (#18929)](https://github.com/OpenCTI-Platform/opencti/pull/21350)<br><sub>OpenCTI-Platform/opencti #21350 · opened 2026-12-23</sub> |
| `OPEN` | [fix!: validate MpTokenMetadata length and hex encoding through Metadata](https://github.com/XRPLF/xrpl4j/pull/956)<br><sub>XRPLF/xrpl4j #956 · opened 2026-12-23</sub> |
| `OPEN` | [refactor: move the math helpers from FeeUtils to MathUtils](https://github.com/XRPLF/xrpl4j/pull/955)<br><sub>XRPLF/xrpl4j #955 · opened 2026-12-23</sub> |
| `OPEN` | [fix: Use underscore in getobject\_Fetch\_Pack\_get category name](https://github.com/XRPLF/xrpld/pull/8720)<br><sub>XRPLF/xrpld #8720 · opened 2026-11-12</sub> |
| `OPEN` | [fix(site): Parse Markdown inside \`\<details\>\` blocks](https://github.com/XRPLF/XRPL-Standards/pull/816)<br><sub>XRPLF/XRPL-Standards #816 · opened 2026-12-23</sub> |
| `OPEN` | [fix: add missing f-string prefix to five binary codec error messages](https://github.com/XRPLF/xrpl-py/pull/1082)<br><sub>XRPLF/xrpl-py #1082 · opened 2026-11-12</sub> |
| `OPEN` | [feat: Add Wallet.from\_mnemonic() for BIP39 mnemonic-derived wallets](https://github.com/XRPLF/xrpl-py/pull/1069)<br><sub>XRPLF/xrpl-py #1069 · opened 2026-10-26</sub> |
| `OPEN` | [fix: reject a too-short multi-signing hex in decode](https://github.com/XRPLF/xrpl4j/pull/952)<br><sub>XRPLF/xrpl4j #952 · opened 2026-12-22</sub> |

</details>

<details>
<summary>Page 5 - pull requests 41 to 50</summary>

| State | Pull request |
|---|---|
| `OPEN` | [fix: reject a path set that ends before its end marker](https://github.com/XRPLF/xrpl4j/pull/951)<br><sub>XRPLF/xrpl4j #951 · opened 2026-12-21</sub> |
| `OPEN` | [chore: remove @Beta from AMM, Clawback, DID, Oracle and MPT types](https://github.com/XRPLF/xrpl4j/pull/932)<br><sub>XRPLF/xrpl4j #932 · opened 2026-12-15</sub> |
| `OPEN` | [fix: Accept \`true\` for the fixed ledger\_entry locators](https://github.com/XRPLF/rpc-spec/pull/42)<br><sub>XRPLF/rpc-spec #42 · opened 2026-12-21</sub> |
| `OPEN` | [refactor: Move generateBlindingFactor() from protocol to test utilities](https://github.com/XRPLF/xrpld/pull/8644)<br><sub>XRPLF/xrpld #8644 · opened 2026-10-27</sub> |
| `OPEN` | [feat: add AssetScale.ZERO and use it for the AssetScale defaults](https://github.com/XRPLF/xrpl4j/pull/933)<br><sub>XRPLF/xrpl4j #933 · opened 2026-12-15</sub> |
| `OPEN` | [refactor: Skip transaction serialization on dry runs](https://github.com/XRPLF/xrpld/pull/8922)<br><sub>XRPLF/xrpld #8922 · opened 2026-12-14</sub> |
| `OPEN` | [fix: \[api\] return proper REST response from auth key pin endpoint](https://github.com/MISP/MISP/pull/11222)<br><sub>MISP/MISP #11222 · opened 2026-10-20</sub> |
| `OPEN` | [FIX: All Plates Stats missing when a plate has only unprintable objects](https://github.com/bambulab/BambuStudio/pull/13385)<br><sub>bambulab/BambuStudio #13385 · opened 2026-11-28</sub> |
| `OPEN` | [cmd/go: clarify test cache behavior for file metadata](https://github.com/golang/go/pull/82377)<br><sub>golang/go #82377 · opened 2026-10-20</sub> |
| `OPEN` | [Enforce the 128 KB emoji size limit in slack-gif-creator validate\_gif](https://github.com/anthropics/skills/pull/2174)<br><sub>anthropics/skills #2174 · opened 2026-11-10</sub> |

</details>

<details>
<summary>Page 6 - pull requests 51 to 60</summary>

| State | Pull request |
|---|---|
| `OPEN` | [fix: Show the Payment Channels row on the account page](https://github.com/ripple/explorer/pull/1386)<br><sub>ripple/explorer #1386 · opened 2026-11-08</sub> |
| `OPEN` | [fix: Skip fee subtraction for sponsor-paid escrow transactions](https://github.com/ripple/explorer/pull/1383)<br><sub>ripple/explorer #1383 · opened 2026-10-26</sub> |
| `OPEN` | [fix: guard against duplicate-id responses in WebSocket handler](https://github.com/XRPLF/xrpl-py/pull/1070)<br><sub>XRPLF/xrpl-py #1070 · opened 2026-10-27</sub> |
| `CLOSED` | [fix: keep type and type\_hex on PathStep and ignore them in the binary codec](https://github.com/XRPLF/xrpl4j/pull/946)<br><sub>XRPLF/xrpl4j #946 · opened 2026-12-21 · closed without merging</sub> |
| `CLOSED` | [docs: document skip/skipAfter limitations under multiphase evaluation (#804)](https://github.com/corazawaf/coraza/pull/1785)<br><sub>corazawaf/coraza #1785 · opened 2026-10-19 · closed without merging</sub> |
| `CLOSED` | [refactor: Pass TMTransaction by pointer in Overlay::relay](https://github.com/XRPLF/xrpld/pull/8731)<br><sub>XRPLF/xrpld #8731 · opened 2026-11-17 · closed without merging</sub> |
| `CLOSED` | [Warn on unrecognized keys in target dictionaries](https://github.com/yonaskolb/XcodeGen/pull/1660)<br><sub>yonaskolb/XcodeGen #1660 · opened 2026-10-23 · closed without merging</sub> |
| `CLOSED` | [feat(chat): auto-favorite nodes on direct message](https://github.com/meshtastic/web/pull/1491)<br><sub>meshtastic/web #1491 · opened 2026-10-27 · closed without merging</sub> |
| `CLOSED` | [fix(ui): separate indicator list column values in the Knowledge tab (#18163)](https://github.com/OpenCTI-Platform/opencti/pull/19154)<br><sub>OpenCTI-Platform/opencti #19154 · opened 2026-10-21 · closed without merging</sub> |
| `CLOSED` | [fix: Skip marker transaction in accountTxPage instead of dropping it](https://github.com/Xahau/xahaud/pull/920)<br><sub>Xahau/xahaud #920 · opened 2026-10-26 · closed without merging</sub> |

</details>

<details>
<summary>Page 7 - pull requests 61 to 62</summary>

| State | Pull request |
|---|---|
| `CLOSED` | [test: port PySpark Catalog.listFunctions doctest](https://github.com/lakehq/sail/pull/2821)<br><sub>lakehq/sail #2821 · opened 2026-10-21 · closed without merging</sub> |
| `CLOSED` | [Fix Accept-Encoding quality parameter handling for gzip](https://github.com/hapifhir/hapi-fhir/pull/8530)<br><sub>hapifhir/hapi-fhir #8530 · opened 2026-10-20 · closed without merging</sub> |

</details>

| State | Issue |
|---|---|
| `REPORTED` | [Archived tasks table: a long archive error is cut off in the State column](https://github.com/BaaRai/ARTEX/issues/1916)<br><sub>BaaRai/ARTEX #1916 · opened 2026-12-21 · closed 2026-12-22 as completed · fix PR #1922 merged</sub> |
| `REPORTED` | [README Setup steps only work on Windows](https://github.com/ephemeralwx/VisioALS/issues/1)<br><sub>ephemeralwx/VisioALS #1 · opened 2026-12-21 · open</sub> |
| `REPORTED` | [Binary codec throws \`java.lang.Error\` instead of exceptions (\`BinaryParser.readFieldHeader\`, \`AmountType.assertIouIsValid\`)](https://github.com/XRPLF/xrpl4j/issues/883)<br><sub>XRPLF/xrpl4j #883 · opened 2026-11-25 · closed 2026-12-15 as completed · fix PR #922 merged</sub> |
| `REPORTED` | [Selector / MultiSelector: empty-search message inside \`role="listbox"\` fails axe \`aria-required-children\` (critical)](https://github.com/meta/astryx/issues/13842)<br><sub>meta/astryx #13842 · opened 2026-11-26 · closed 2026-11-27 as completed · fix PR #12087 merged</sub> |
| `REPORTED` | [\[Feature\] audit: flag physical CSS properties on RTL pages](https://github.com/pbakaus/impeccable/issues/1113)<br><sub>pbakaus/impeccable #1113 · opened 2026-10-22 · closed 2026-11-09 as completed · fix PR #1114 merged</sub> |
| `REPORTED` | [CI example runs \`--lint\` on an unformatted codebase (exits 1 on first run)](https://github.com/swiftformat/SwiftFormat/issues/2782)<br><sub>swiftformat/SwiftFormat #2782 · opened 2026-10-19 · closed 2026-10-23 as not planned · fix PR #2783 closed without merging</sub> |
| `REPORTED` | [\`--help\` omits \`context\` and other routed commands while listing \`telemetry\`](https://github.com/pbakaus/impeccable/issues/1085)<br><sub>pbakaus/impeccable #1085 · opened 2026-10-19 · closed 2026-10-20 as not planned</sub> |
<!-- UPSTREAM:END -->

<details>
<summary><b>Field notes: what each merged change does</b></summary>

- **impeccable** · [Add Arabic-script specifics to hardening reference](https://github.com/pbakaus/impeccable/pull/1084). Merged: the hardening guide now covers Arabic-script text: keep zero-width non-joiners, handle the Persian and Arabic forms of Yeh and Kaf, and format digits and calendars by locale.
- **impeccable** · [audit: add RTL checks to Responsive Design dimension](https://github.com/pbakaus/impeccable/pull/1114). Merged: the audit's responsive score now includes right-to-left checks: on pages declared RTL, physical CSS such as `margin-left` becomes something to verify in the render, with the cases where it is still correct.
- **OpenCTI** · [Fix SMTP configuration margin and empty value display](https://github.com/OpenCTI-Platform/opencti/pull/19110). Merged: an empty setting shows the platform's plain dash instead of a dash in a chip.
- **OpenCTI** · [Align info icon tooltips in user creation form](https://github.com/OpenCTI-Platform/opencti/pull/19108). Merged: on the user creation form the info icons now sit level with their labels, 4px from the text; on the Confidences tab the icon now sits level with its label; in the user sidebar the icons, which sat flush against their text, are now 4px from it.
- **OpenCTI** · [Align info icons in CSV and JSON mapper forms](https://github.com/OpenCTI-Platform/opencti/pull/19663). Merged: seven misplaced icons and gaps across the CSV and JSON mapper forms are fixed: each info icon lines up with the label or field it explains, the CSV separator options get room below their label, and each JSON attribute's settings icon is level with its JSON Path input.
- **OpenCTI** · [fix(backend): iterate not-yet-handled relationships when restoring a cluster](https://github.com/OpenCTI-Platform/opencti/pull/20988). Merged: restoring a deleted group of linked objects from the trash now brings all of it back; when one relationship pointed at another that came back later, the restore used to stop with a false `cycle detected` error. The fix is @YAMRAJ13y's, carried over from an earlier pull request; the regression test and the review changes are mine.
- **OpenCTI** · [fix(client-python): log a scheduled run that raised only warnings as a warning](https://github.com/OpenCTI-Platform/opencti/pull/21331). Merged: a scheduled connector run that collected only warnings is logged as a warning and stays out of the error count; one real error in the group still counts the run as failed.
- **xrpl4j** · [Correct 2-byte variable-length decode formula in BinaryParser](https://github.com/XRPLF/xrpl4j/pull/858). Merged: the Java library's binary codec now decodes field lengths of 193 to 12,480 bytes correctly, which it had been reading 12,242 too low.
- **xrpl4j** · [fix: fail fast on truncated input in BinaryParser.read(int)](https://github.com/XRPLF/xrpl4j/pull/881). Merged: a field that claims more bytes than the input holds now fails with one error naming the shortfall, and an empty blob decodes instead of throwing.
- **xrpl4j** · [fix!: throw IllegalArgumentException for reserved VL first byte and encode overflow](https://github.com/XRPLF/xrpl4j/pull/882). Merged: a reserved length byte and a value too long to encode used to throw a JVM `Error` that slipped past the codec's own error handling; both are now exceptions that the usual `catch (Exception e)` handles.
- **xrpl4j** · [fix!: throw IllegalArgumentException instead of Error in the binary codec](https://github.com/XRPLF/xrpl4j/pull/922). Merged: with the codec's last four `Error` throws replaced, bad field headers and out-of-range amounts reach a caller as `IllegalArgumentException`, with their messages unchanged.
- **xrpl4j** · [fix: map ParentBatchID and DeliveredAmount in TransactionMetadata](https://github.com/XRPLF/xrpl4j/pull/947). Merged: transaction metadata keeps two fields it used to drop on reading: `ParentBatchID`, which links an inner Batch transaction to its outer one, and the metadata's own `DeliveredAmount`.
- **xrpl4j** · [feat: add Payment.deliverMax() for the DeliverMax field](https://github.com/XRPLF/xrpl4j/pull/948). Merged: a Payment read from xrpld exposes `DeliverMax`, the API v2 name for its amount, through `deliverMax()` instead of leaving it among unknown fields.
- **xrpl4j** · [fix: accept a hex issuer next to mpt_issuance_id in HopType](https://github.com/XRPLF/xrpl4j/pull/949). Merged: an MPT path step whose issuer is written as a hex account id now encodes, where the issuer check used to reject it before comparing anything; a mismatched issuer is still refused.
- **xahaud** · [fix: use deterministic parentCloseTime for ClaimReward sfRewardTime](https://github.com/Xahau/xahaud/pull/927). Merged: behind the `fixClaimRewardTime` amendment, a reward claim stores the parent close time of the ledger being built, not of each server's own last validated ledger; until validators vote the amendment in, nothing changes.
- **OrcaSlicer** · [Stop macOS text replacement rewriting multiline settings fields](https://github.com/OrcaSlicer/OrcaSlicer/pull/17976). Merged: on a Mac with a system text replacement such as `<=` to `≤`, showing a multiline settings field no longer rewrites its text, so stock start G-code that uses `<=` still slices. Release v2.5.4 replaced this code with a broader fix by @raistlin7447 that covers more fields.
- **OrcaSlicer** · [fix: use filament shrinkage on models painted all over with one filament](https://github.com/OrcaSlicer/OrcaSlicer/pull/18065). Merged: shrinkage compensation stays on for a model painted all over in one filament, because the base filament that never prints is no longer counted, and its different shrink value no longer switches compensation off.
- **cboard** · [refactor: share useBoardsFetcher with LoadBoardEditor](https://github.com/cboard-org/cboard/pull/2734). Merged: the load-board dialog uses the same loader as the communicator dialog, so late answers no longer replace newer ones, and local boards are listed when the server fails.
- **opensource.ripple.com** · [Fix broken links in XLS-85 and XLS-82 feature pages](https://github.com/ripple/opensource.ripple.com/pull/242). Merged: two feature-page links reach live pages: token escrow points at its published spec, and the MPT DEX documentation card at xrpl.org in place of a preview build.

</details>

<!-- UPSTREAM_CAPTION:START -->
<sub><code>GENERATED</code> 2027-01-02 from GitHub's API by <a href="./gen/stats_cards.py">gen/stats_cards.py</a>: 19 merged · 34 open · 9 closed without merging. Practice repositories are left out. Go merges through Gerrit, so a Go pull request counts as merged when Gerrit's bot says so. If a daily run fails, this date stops moving.</sub>
<!-- UPSTREAM_CAPTION:END -->

---

### 01 · HelloGitty: the public tool behind the log

<code>PUBLIC</code> **[FawwazLawal/hellogitty](https://github.com/FawwazLawal/hellogitty)**<br>
<sub>Go · SQLite · <a href="https://github.com/FawwazLawal/hellogitty/blob/main/LICENSE">Business Source License 1.1</a>, free for non-commercial use · <a href="https://github.com/FawwazLawal/hellogitty/releases/latest">v0.2.0 (47)</a>, tag <code>v0.2.47</code>, released 2026-12-14</sub>

**HelloGitty is a local dashboard for open-source work: every pull request and issue you have
out on GitHub, sorted by whose move it is, beside the health of the projects you follow.** I
built it to run the work in the ops log, and it's the one project of mine here that you can
install and check for yourself. It refreshes your own work every 5 minutes and the projects you follow every hour, keeps it all in SQLite, and serves a self-contained page on `localhost`: no build
step, no CDN, and it works offline.

<img src="./assets/work/hellogitty-split.webp" width="100%" alt="HelloGitty on localhost, split on a diagonal: dark mode on the left, light mode on the right, each half labelled on a tab above it. Counts from 2026-11-10. The top tiles read 9 needs you, 18 open pull requests, 84 repositories and 4,209 API calls left this hour. The pipeline panel counts 26 opened, 18 open, 5 merged and 3 closed, a 62 percent merge rate. Your work lists 9 items that need you; the four in view are your move: two xrpl-py pull requests whose branches are behind main, a Meshtastic web pull request failing its Vercel check, and a rippled pull request behind develop. The tracked repositories table shows corazawaf/coraza, golang/go, hapifhir/hapi-fhir, lakehq/sail, meshery/meshery, MISP/MISP and OpenCTI-Platform/opencti, all passing the gate. Conversations reads: no conversations need you right now.">
<p align="center"><sub><i>My own instance, a dev build labelled v0.2.0 (41), in both of its themes. Captured 2026-11-10, so its counts are older than the log above.</i></sub></p>

```sh
go install github.com/FawwazLawal/hellogitty/cmd/hellogitty@latest
```

**Status:** public; needs Go 1.26+ and a GitHub token ([quick start](https://github.com/FawwazLawal/hellogitty#quick-start)).
Proven: it runs, and its tests run before every tagged release ([workflow](https://github.com/FawwazLawal/hellogitty/blob/main/.github/workflows/release.yml)).
Not yet shown: anyone using it but me.

**Also:** [HelloGitty for Chrome](https://github.com/FawwazLawal/Hello_Gitty_Ext), the same board as a Chrome extension, its classifier compiled to
WebAssembly from HelloGitty's own code. Builds from source; not yet on the Chrome Web Store.

---

### 02 · Systems: how I work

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

### 03 · Toolkit: what I work with

<code>STATED</code> <sub>my list; Go, Python, Swift and GitHub Actions can be read in the public code linked above.</sub>

<details>
<summary><b>Open: languages, platforms, delivery, background</b></summary>

- **What I build:** software that runs hardware: field operations, drones, and engineering tools
- **Languages:** Go · Swift · Python · Kotlin
- **Apple:** SwiftUI · Xcode
- **Delivery:** Docker · GitHub Actions
- **XRP Ledger and Xahau, merged:** xrpl4j · xahaud · Ripple's open-source site
- **XRP Ledger, open:** xrpld (formerly rippled) · clio · xrpl-py · XRPL Explorer · rpc-spec · XRPL-Standards · the docs portal
- **Security tools:** OpenCTI (merged) · MISP and Falco's charts (open)
- **Background:** B.S. Cybersecurity · B.S. Electrical Engineering (in progress)
- **Certifications:** Security+ · CySA+ · PenTest+ · Associate of ISC2

### How this page is built

Everything that moves or updates comes from a script in [gen/](./gen); only the source
footage, three Google Flow clips, is not committed. The [daily workflow](./.github/workflows/stats.yml)
refreshes the merged count and the ops log.

```mermaid
flowchart TD
  F["Footage generated with Google Flow<br/>(not committed)"] --> A["gen/ascii_film.py<br/>every frame in 0/1 glyphs"]
  A --> T["gen/title_cards.py<br/>titles, cursor, loops, stills"]
  T --> B["The film"]
  S["App captures"] --> W["gen/work_shots.py<br/>framing, location blur"]
  W --> P["Screenshots"]
  G["GitHub's API"] --> C["gen/stats_cards.py<br/>once a day"]
  C --> L["Ops log and merged count"]
```

</details>

---

### 04 · Exit: check the record

<code>PUBLIC</code> <sub>every link opens a public record</sub>

<details>
<summary><b>Open: four public records to walk out through</b></summary>

- **Run it.** [HelloGitty](https://github.com/FawwazLawal/hellogitty) installs with one `go install` and runs on your machine.
- **Follow it upstream.** [My pull requests to other people's projects](https://github.com/search?q=is%3Apr+is%3Apublic+author%3AFawwazLawal+-user%3AFawwazLawal&type=pullrequests&s=created&o=desc), live on GitHub, newest first, closed ones included.
- **Read the code.** My [public repositories, with forks hidden](https://github.com/FawwazLawal?tab=repositories&type=source).
- **Watch the whole shot.** [The uncut 15.7-second film](./assets/bands/film.webp) (4 MB), every frame redrawn in 0/1 glyphs.

</details>

---

<p align="center"><code>&gt; end of transmission</code></p>
i do because of those who have done for me.

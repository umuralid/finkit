# FinKit Global v4 — Smart Finance Edition

An original Apple-inspired, global personal finance web application. No runtime dependencies, no account, no mandatory paid services. The design uses system fonts, translucent surfaces, a desktop sidebar, responsive mobile tabs, light/dark/system themes and native-style dialogs.

## Start locally

Extract the ZIP, enter its `finkit-global` directory, and run:

```sh
python3 -m http.server 8000
```

Open http://localhost:8000/. Use HTTPS or localhost for the private vault. Opening the HTML directly as a file is not a supported vault deployment. Guest calculators remain available without a password and without persistent financial records.

## Deploy on GitHub Pages (free public repository)

1. Use the existing public `umuralid/finkit` repository. Make an encrypted backup with v3, close other FinKit tabs, and copy the new release contents into the repository (do not delete `.git`).
2. Extract the ZIP. Upload the **contents inside `finkit-global/`**, not the enclosing folder, to the new repository root. Include `.nojekyll` if uploading through Git or a file picker that allows hidden files; this small static app does not need Jekyll or a custom workflow.
3. Commit the files to `main`. In Settings → Pages, choose Deploy from a branch → main → / (root) → Save.
4. Check the Pages deployment. The expected URL for GitHub user `umuralid` is `https://umuralid.github.io/finkit/` after successful deployment. The v4 package has not been pushed or deployed by the package author.
5. On the deployed site, run the release checklist below with dummy records, before trusting it with real data. On iPhone, use Safari → Share → Add to Home Screen. Installation behaviour varies by browser. If upgrading v2/v3, load the online version and confirm v4 before entering new data; an old cached v2 page is not encrypted. Do not run v3 and v4 together, or downgrade after adding v4 records: v3 validation cannot preserve the new fields. Close older tabs and keep a backup before upgrading.

## What's included

506 selectable calculator screens: the original 254 plus 250 explicitly labeled editable scenario presets and two additional dated regional tax estimators. Presets reuse formulas; these are not 506 independent algorithms. Search, favourites, financial records, charts, budgets, goals, backup/restore, CSV and 12 lessons are preserved.

251 country/territory choices (including Worldwide/other) and 154 currency codes. Currency suggestions use a bundled locale mapping; they are editable, not legal-tender or exchange-rate data. The workspace has one currency at a time. Changing country does not change the currency of an occupied ledger. Export records and clear the ledger before changing its currency. Calculators have an independent currency setting, with fixed currency on region-specific tools. Manual FX calculator uses a user-entered rate; no live market prices or automatic currency conversion. Existing v1 backups without regional settings import as India/INR.

Eighteen partially localized interface languages: Italian, Korean, Dutch, Indonesian, Turkish, Vietnamese, Thai, Malay, plus the original ten: English, Tamil, Hindi, Spanish, French, German, Portuguese, Arabic, Japanese and Chinese. English is the full-content language; other languages partially translate navigation and core labels. Arabic uses RTL layout; full translation and accessibility audit remain future work. Keyboard focus outlines, reduced-motion support, labels and responsive layouts are included.

## Tax and calculation scope

Salary tax comparison and old-regime tool cover FY 2025–26 / AY 2026–27, resident individuals under age 60, ordinary slab-rate income and taxable income up to ₹50 lakh. New-regime tool is based on ordinary slabs, standard deduction, rebate and marginal relief applicable in FY 2025–26 and tax year 2026–27. Includes 4% cess; excludes surcharge, special-rate income, statutory rounding, validation of eligibility and many filing details. Inputs for other deductions are supplied by the user. For a complete assessment, use official tools or a qualified professional. Scheme calculators are generic projections with editable assumptions, not official scheme payout engines or live rates. Investment returns are hypothetical. SIP uses month-end contributions and an effective annual return; reducing-balance EMI uses a nominal annual rate divided by 12. Refer to each calculator's own assumptions.

Official references for v1–v3, checked on 2026-12-08:
- https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1
- https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/itr-2/itr-2-faqs
- https://www.incometaxindia.gov.in/documents/20117/15766092/FAQs-Budget-2026%2BUpdated.pdf/daf54d14-aca9-c4ea-b786-598fd2f8d4c4?t=1771846962606 (pp. 64–65)

### Additional regional modules
- United States: 2026 federal ordinary taxable-income bracket estimates for single, joint, head of household and married separate. Before credits; excludes state, payroll and special taxes. https://www.irs.gov/irb/2025-45_IRB
- UK: 2026–27 England, Wales and Northern Ireland ordinary income estimates, standard personal allowance and taper. Excludes Scotland, National Insurance and special income. https://www.gov.uk/government/publications/rates-and-allowances-income-tax/income-tax-rates-and-allowances-current-and-past
- Canada: 2026 federal brackets before credits; excludes provincial/territorial tax and payroll deductions. https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/current-year.html
- Additional account projections for Australia, New Zealand, Singapore, Japan, Germany, France, Ireland, South Africa and UAE, plus US/UK/Canada. These are generic savings math, not scheme-specific tax, eligibility or contribution-limit engines. Sources checked December 8, 2026. All other countries can use universal calculators.

### v4 regional tax additions
- Australia: 2025–26 full-year resident ordinary taxable-income brackets. Excludes Medicare levy, offsets, HELP and rounding. https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents
- New Zealand: ordinary taxable-income brackets from 1 April 2025. Excludes ACC levies and credits. https://www.ird.govt.nz/income-tax/income-tax-for-individuals/tax-codes-and-tax-rates-for-individuals/tax-rates-for-individuals
- The two dated modules are bracket estimates, not filing engines. Other existing regional estimates are unchanged.

## Smart finance workspace (v4)

- Dashboard adds a financial-health ring and local rules for savings, cash reserves, debt payments and budget overruns. The score uses 40% savings (20% target), 35% cash reserves (6 months target) and 25% debt-payment ratio (40% upper reference). It is an educational heuristic, not a credit score, risk rating or financial recommendation. Missing income or expense records prevent a score; incomplete records can still distort it.
- Up to 20 separate profiles within the same encrypted vault. Each has its own original ledger, currency, budgets, goals, assets and smart workspace. Profiles are not separate security principals: anyone with the vault password can access them. All profiles are included in the encrypted backup. A single-profile consolidated household total, independent profile passwords, and automatic cross-device sync are not implemented. Old v3 software cannot preserve the new fields, so do not downgrade after migration.
- Manual account balances and investment holdings can use different currency codes. Totals are grouped by currency; credit balances are subtracted. Accounts, holdings and dividends are separate from the original ledger and portfolio to avoid double counting; they are not automatically reconciled. Holdings track units, per-unit cost, price, and unrealized gain. No live prices, brokerage integration, realized-lot accounting or automatic FX conversion.
- Financial calendar: sorted due-date list, recurring weekly/monthly/yearly or once, manually record into the active ledger and advance the due date. Short months clamp the date; subsequent recurrence uses the clamped day. Subscription monthly cost is a normalized estimate (weekly × 52/12, yearly ÷ 12). SIP is a scheduled cash-flow record, not an automatic purchase or holding update. No automatic bill payment or background reminders.
- Import: CSV or TXT using Date, Description, Amount (positive income/negative expense) or Date, Description, Debit, Credit; optional Type field. ISO dates, or ordinary 1900-system Excel serial dates (modern dates). XLSX imports only sheet1, common inline/shared strings and numeric cells; formula cells, macros, legacy XLS, encrypted workbooks and unusual formats are unsupported. Workbook/file and expansion limits apply. PDF import is an experimental narrow parser: complete ISO-date CSV rows embedded as uncompressed PDF literal Tj strings only, not ordinary bank PDFs or scanned documents. Check every extracted row against the source; for unsupported documents, export CSV or paste formatted text. Preview first 20 rows with counts, user confirmation, deterministic keyword categories, and duplicate detection based on date/name/type/amount; identical legitimate purchases may need manual entry. All imported values are assumed to use the active ledger currency. No upload or external parser.
- Receipt capture: local image preview, optional TextDetector when supported by the browser, and mandatory manual merchant, date and amount review. No bundled OCR engine, no automatic receipt parsing or image persistence. 
- Monthly financial report: browser Print / Save as PDF from a local report view. Generated files are plaintext; browser print availability varies.
- Vault password rotation verifies the old password, generates a fresh salt and derived key, then atomically replaces the encrypted envelope using revision checks. Old exported backups continue to require their original password. Keep a fresh encrypted backup. No biometric or external authentication, independent audit or hardware-backed key claims.
- Public calculators include copyable iframe markup and do not read the vault. Calculator content remains English; expanded navigation localization is partial. PWA cache version bumped, all pages precached; performance and offline behavior need hosted testing.

## Privacy and analytics

### Local vault and first launch

- Create a password-protected vault using a unique passphrase (12+ characters; prefer a longer randomly generated passphrase). No account or recovery service. Use guest mode for calculations without persistent records; guest edits are temporary. The vault can be opened only in the same browser profile and origin, unless you export/import a backup.
- The workspace is encrypted with AES-256-GCM using a nonextractable Web Crypto key. PBKDF2-HMAC-SHA-256 uses a fresh 128-bit salt per vault and 600,000 iterations. Every write uses a fresh random 96-bit IV and 128-bit authentication tag. The versioned envelope and revision are the only financial payload persisted in IndexedDB (`finkit-private-v3`, store `vault`, record `primary`). The password and derived key are not written to storage. While unlocked, the app necessarily holds decrypted records in JavaScript memory and the UI. Browser/OS memory management may retain copies; lock is not guaranteed secure memory erasure.
- Existing v1/v2 localStorage records on the same origin are migrated after the user creates a vault. The legacy key is removed only after the encrypted transaction succeeds. This is not secure erasure of disk snapshots or old backups. Corrupt legacy data may require recovery from a separate backup before migration. There is no automatic synchronization.
- Manual lock and configurable 1/5/10/15/30-minute inactivity lock (five minutes by default); reload requires the password. Lock removes the rendered financial workspace, resets decrypted state and drops the active key reference. The browser may throttle background timers, so this is not a guaranteed hard security boundary. A stale tab cannot silently replace a newer revision; if a pending save fails, an encrypted recovery snapshot can be retained in memory during lock. Unlock it and export a backup before reloading. If even encryption fails, the view is masked and the user can retry locking. The app warns before navigation with unsaved changes where the browser permits it.
- Settings → Privacy provides estimated origin-level storage usage and the browser's persistent-storage request. Browser permission, quotas, eviction, storage clearing and installed app storage behavior vary. Persistent storage is not a backup.
- A reminder appears on the dashboard and settings if the last backup export was more than seven days ago or has never been initiated. It is an in-app reminder, not a background push notification.

### Backup and device migration

1. Unlock the source device and open Settings → Data & backup → Encrypted backup. Save the `.finkit` file and remember the source password. Export time is recorded when a download is initiated, not when the browser confirms that the file was saved.
2. Move that encrypted file to the destination device using a method you control.
3. Create or unlock a vault on the destination. Choose Restore backup and select the file. Enter the **source** backup password. The restore replaces destination records only after successful decryption, validation and encrypted write; it encrypts the restored records with the destination vault key. Export the destination first if you want to keep its existing records. No merge or automatic sync is implemented.
4. The original v1/v2 JSON import format is still supported via a confirmation dialog; it is converted to encrypted storage. Legacy JSON files and CSV exports are readable and must be handled privately. CSV export explicitly warns about plaintext.

### Security limits

No independent security review has been performed. Encryption at rest does not defend against malicious code running on the same origin, compromised browsers/extensions, malware, password theft, a weak passphrase, or physical access to an unlocked session. A static website can also change its code on future updates; trust the publisher and inspect release changes. GitHub Pages projects under the same account share an origin, so a dedicated HTTPS origin is preferable for stronger isolation. Other same-origin scripts can access or modify IndexedDB ciphertext and can attempt offline guessing. Clearing browser data can remove the vault; backups and forgotten passwords cannot be recovered by FinKit. If you need to reset a forgotten vault, first preserve any existing encrypted backup, then use a separate browser profile or explicitly clear site data (which can affect other projects sharing the origin). Do not store account credentials, bank account numbers, government IDs, or other unnecessary sensitive information. Do not rely on this prototype as your sole copy of important records. No cloud database, bank connections, or financial record transmission are required.

Optional first-party usage telemetry is implemented as a disabled-by-default adapter in `app.js`. No financial data, calculator values, user-created labels or record IDs are included. It sends only event type and an allow-listed page/tool ID when a user opts in and the owner configures an HTTPS endpoint. No third-party script is loaded. For a deployment with no analytics service, leave `TELEMETRY_ENDPOINT=''`. The optional `analytics/` directory provides a minimal Cloudflare Worker + D1 aggregate-count backend template; free tier limits and service terms apply. It is not deployed or connected. Counts reflect consenting visits/page/tool events, not unique people. Provider infrastructure may still process network metadata; disclose that in a site privacy notice if enabled.

## SEO and release checks

506 standalone functional calculator pages, a directory, per-page metadata and canonical URL, robots.txt, and a 508-URL sitemap. Default public URL is the proposed https://umuralid.github.io/finkit/. If using a different URL, run `FINKIT_BASE=https://your-domain.example/ node scripts/build-pages.js`. Submit the deployed sitemap to Search Console; indexing/ranking is not guaranteed. The static calculator pages do not emit telemetry. The v4 service worker precaches the app shell, vault code and all 506 calculator pages plus directory/assets after a successful hosted installation. It serves a consistent cached release; bump the cache version in `sw.js` for subsequent releases. Direct calculator pages do not read the private vault. Service worker install, offline navigation and browser storage policies still need live testing.

## Tests and release checklist

Run locally with Node.js 22+ and Python Playwright/Chromium. The inline UI adapter additionally requires Python `cryptography`.

```sh
node tests/engine.test.js
node tests/vault.test.js
node tests/smart.test.js
python tests/seo_test.py
FINKIT_INLINE=1 python tests/privacy_browser_test.py
FINKIT_INLINE=1 python tests/smart_browser_test.py
# For real browser storage / PWA verification:
# Terminal 1:
python3 -m http.server 8765
# Terminal 2, with FINKIT_INLINE unset:
python tests/privacy_browser_test.py
python tests/smart_browser_test.py
```

Results in this build: 27 numerical test groups passed, including all 506 default calculations; five native Node.js Web Crypto test groups passed for AES-GCM encryption, independent IVs, nonextractable keys, wrong-password rejection, tamper detection, malformed envelopes, and re-encryption with a destination password. 13 inherited Chromium UI regression groups and 10 additional smart workspace UI groups passed using an in-memory test adapter with actual test encryption, including migration, locking, reload simulation, backup and separate-profile restoration, stale-tab conflict handling and previous workspace features. Standalone calculator pages and all sitemap links passed SEO tests. The adapter exercises UI integration, not the actual browser IndexedDB API. HTTP and HTTPS navigation were blocked by the build environment, so the actual browser IndexedDB transaction implementation, hosted service worker, storage estimate/persistence and offline reload have NOT been end-to-end verified. Production telemetry remains unconfigured and untested. Eight new Node.js smart test groups passed (tax, CSV, recurrence, profile and validation). PDF fixture extraction is not general bank statement compatibility. Report preview passed, actual browser print dialog and receipt OCR still need live verification.

Before inviting users:

- Confirm that the actual v4 vault creates and unlocks under HTTPS with dummy data. In browser developer tools, inspect IndexedDB to confirm that only the encrypted envelope and revision persist; verify that the legacy localStorage key is removed after migration. Test a reload and a second tab, and ensure stale writes fail without overwriting records.
- Test wrong passwords, tampered backup files, guest mode, five-minute inactivity lock, and device migration using an encrypted backup. Verify that a failed restore does not modify existing data.
- Request persistent storage and inspect the reported status. Test fresh first-load service-worker installation, disconnect the network and reload, unlock the vault and calculate offline. Repeat on Chrome, Safari (including iOS Home Screen), Firefox and Android.
- Test responsive layouts, keyboard navigation, and backups on target browsers. Keep existing backups. Confirm no network requests contain financial state. Conduct independent security review before handling sensitive real data.
- Analytics is optional: configure an aggregate endpoint only if needed, publish a clear privacy notice, test consent and inspect network payloads. It is not a count of unique individuals. All mandatory services can remain free.

## Upgrade checklist for the deployed v3 site

1. Export and verify a v3 encrypted backup before replacing files; use dummy records first. Close all old tabs. Do not use the app concurrently across release versions.
2. From a clean checkout of `umuralid/finkit`, copy the contents of this release (including `.nojekyll`) into the checkout. Run the tests, `git status`, then commit and push. Do not remove `.git` or force-push. No new workflow is needed for branch-based Pages.
3. After successful Pages deployment, close the installed app and other tabs, reopen online, and verify the sidebar says v4. If the service worker still serves v3, close all tabs and reopen online after update; do not clear site storage to force a refresh, because that can erase the vault.
4. With dummy records, create a second profile in a different currency, rotate the vault password, lock/unlock, export/restore the backup, test an import, and test offline startup. Use the dedicated-origin recommendation and independent security review before trusting sensitive financial records. Avoid downgrading to v3 after new records have been saved.

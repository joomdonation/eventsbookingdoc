# Documentation restructure implementation

Implemented on the owner's `restructure` branch after approval on 5 December 2026. No commit, merge, push, or publication was performed by the agent.

## What changed

The guide now has the approved thirteen visible chapters:

| Order | Title | Primary route |
| --- | --- | --- |
| 1 | Getting Started | `/getting-started` (also the home page) |
| 2 | Core Setup | `/basic-setup` |
| 3 | Displaying Events | `/frontend-items` |
| 4 | Payments & Pricing | `/payments-pricing` |
| 5 | Features | `/features` |
| 6 | Emails & Messages | `/emails-messages` |
| 7 | Managing Events & Registrants | `/registrants-management` |
| 8 | Frontend Management | `/frontend-management` |
| 9 | Integrations | `/integrations` |
| 10 | Scheduled Tasks & Maintenance | `/scheduled-tasks` |
| 11 | Troubleshooting | `/troubleshootings` |
| 12 | FAQs | `/faqs` |
| 13 | Developer Documentation | `/developer-documentation` |

Features has six real navigation groups. Payment-provider guides remain together under Payments & Pricing, without a new top-level chapter or extra special prominence. Existing provider URLs are unchanged, including Stripe Checkout and the PayPal URL linked from extension source.

Site modules, article embedding, search, and attendee-list display now sit alongside menu-page guides. Recurring Events and Additional Dates stay together under event setup. Event operations are separate from event configuration. The original registrant-management overview is retained as the Registrants group guide; it was not replaced by a short chapter introduction.

New landing pages direct readers to maintained guides rather than repeat full procedures. The shared Plugin & Add-on Index includes the individual plugin/add-on guides, payment methods, and additional plugins documented together in profile, newsletter, and reminder workflows.

## Route and asset compatibility

Compatibility is implemented in page front matter using Grav's `routes.default` and `routes.aliases`, supported by the installed Grav 1.7.53.10 code. No live site configuration change is needed for those mappings.

- Surviving branches retain existing slugs. Moving a page in the physical hierarchy does not necessarily change its canonical route.
- Payment-provider, module, email-tag, tool, and registrant child URLs are retained through explicit default routes where necessary.
- Guides given a new canonical Features or Integrations route retain their old entry paths as aliases. Grav resolves the aliases to the same page and media, without maintaining duplicate setup guides.
- The old Plugins entry opens the shared index. The old Paid Add-ons entry redirects to it; Advanced Features opens Features.
- The existing eight Basic Setup / Paid Add-ons compatibility redirects point directly to their maintained final routes.
- The PayPal legacy anchor `use-paypal-with-none-supported-currency` is unchanged. A legacy custom-fee-field anchor is also retained.
- Historical material lives in a hidden `99.legacy` navigation branch. Existing publication states remain; historical pages are excluded from the current documentation taxonomy/search. This is not a public fourteenth chapter.

The exhaustive pre-migration inventory and decisions are in `manifest.csv` and `manifest.json`. Original asset hashes and original page bodies are retained in the manifest; original chapter prose is also saved under `original-landing-pages` for comparison. `route-map.json` records link rewrites.

## Focused content review

| Candidate | Result |
| --- | --- |
| Registration-workflow coverage | Kept the existing Basic Concept explanation of individual/group versus cart. No redundant new guide. |
| Reminder/task duplication | Shortened repeated event-setup instructions in the two reminder task guides; retained task prerequisites, scheduling, eligibility, parameters, and consequences. |
| Two update-troubleshooting guides | Consolidated into Update Not Working. The other URL redirects there and is hidden from navigation/search. It contained Membership Pro-specific instructions; its original body remains in the inventory. Fixed the maintained guide's unfinished installation reference. |
| Missing invoice logo versus black border | Kept separate: these are different symptoms. |
| FAQ recipes and purchasing questions | Kept useful short answers, with maintained setup links. Moved file-deletion and Helix troubleshooting to the troubleshooting branch while retaining their old URLs. No commercial policy changes. |
| Legacy plugins and duplicate template branch | Retained outside current navigation with their existing publication states. No blanket redirects to technically different replacements. |
| Dated Twitter/blank-template/Helix advice | Preserved pending a dedicated technical applicability review; no new compatibility claims. |
| Other administrator references | Themes, Export Templates, Mass Mail Templates, and Share Translation remain candidates for a later coverage review, not invented new guides. |

Quick Setup now directly links to Emails & Messages before launch; Configuration and Core Setup also link to the maintained message guide. The original Quick Setup screenshot work was preserved.

## Verification

`verification.json` is the machine-readable result. The isolated checks cover:

- Every original page has a recorded destination, and all original entry routes resolve.
- Every original media/download file is present with an unchanged SHA-256 hash.
- Exactly thirteen current top-level chapters are visible; contributor materials do not enter the page tree.
- Page bodies render using installed Grav, and seven representative pages render through the full Learn2 theme.
- Rendered internal links, local media, and section anchors resolve. Heading-anchor validation accounts for the installed Anchors plugin's browser-generated IDs.
- The existing PayPal path and explicit legacy anchor remain on the same guide. The broken common-tags link now reaches Category Information.

No browser visual review or live HTTP smoke test is claimed: the in-app browser could not reach the temporary local server, and shell networking is restricted. The current local documentation site's page tree was not replaced. The checks use a separate temporary copy and the installed theme/plugin code.

### Repeat the checks

From the repository root, run:

```powershell
python .contributors/restructure/run_checks.py --grav-root D:\www\docs\eventsbooking
git diff --check
```

The runner needs Python, PHP, and the existing Grav installation (including vendor dependencies and the Learn2/Antimatter themes). It copies the required runtime and current public page folders to temporary storage, renders there using an in-memory cache, and updates `verification.json`. It does not download dependencies, start a server, change the installed site, or mutate Git.

`migrate.py` and `navigation.py` are guarded one-time execution records. Do not rerun them to edit the maintained documentation.

## Review and deployment

Review the branch diff and the new chapter/group pages before committing. Git can recognize moved files when the changes are staged; the inventory and asset hashes also account for each original file.

When deploying, back up the destination page tree and replace it with the branch's current public page tree. Do not simply overlay the new folders on the old tree: obsolete copies of Plugins, Modules, Advanced Features, and moved setup pages can register conflicting routes. Preserve the page front matter containing route compatibility mappings.

Keep `.contributors`, `.git`, IDE files, AGENTS.md, and WRITING_GUIDELINES.md out of the served documentation deployment. Planning materials are versionable in `.contributors/restructure`; the inspected Grav configuration also has `pages.ignore_hidden: true`. Retain deployment exclusions rather than rely solely on a Git ignore rule.

After copying to a review installation, clear Grav's page/cache data and check sidebar expansion, breadcrumbs, previous/next navigation, search, table-of-contents links, old payment-provider URLs, and representative old image/download links in a browser. These deployment/browser checks remain the final environment-specific review.

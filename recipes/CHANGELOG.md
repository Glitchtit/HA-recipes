## 2.10.17

- When the AI gives up after its retries, the import says why (such as a used-up quota or Ollama not answering) instead of only "Failed to summarize recipe page"
- An import whose phone drops the connection before the answer arrives no longer logs "Scrape failed", since the recipe was saved

## 2.10.16

- "Missing + opened" follows the servings you type in Add to shopping list, instead of the recipe's own count
- An import whose phone hangs up before the answer arrives no longer leaves an error traceback in the log

## 2.10.15

- Recipes from ica.se import again instead of failing with "403 Client Error: Forbidden"

## 2.10.14

- Fully stocked recipes are listed before ones with ingredients running low
- "Missing + opened" is offered whenever an opened pack covers part of an ingredient, and no longer when it would add the same as "Only missing"

## 2.10.13

- The Gemini and Claude API keys are hidden on the app's settings page

## 2.10.12

- A print address (or Storage address) typed with a slash at the end, such as http://host:8100/, no longer makes every print fail with "Not Found"
- Recipe cards show an amber "N low" badge when ingredients are only partly in stock, instead of a tick
- The "Already saved as" check also catches the same link with a #anchor, tracking parameters (utm_*, fbclid, gclid) or a capitalised site name (Valio.fi)

## 2.10.11

- A link pasted with a bracket or punctuation after it, as in "try this (https://…)", imports the recipe instead of a missing page
- Add to shopping list asks how many servings to buy for, starting at the recipe's own count, like Cook
- Importing a link you have saved already makes no second copy: it says "Already saved as" with the recipe's name
- Pages that don't name their character set no longer import with garbled letters (ä, ö and the like)
- Imported recipes get their picture also when the page nests its recipe data

## 2.10.10

- Importing a pasted phone share text, or an address without https:// such as www.valio.fi/…, now imports the link in it. Text without a link gets "Paste the recipe's web address"
- Real gram weights of eggs, onions, garlic and the like stay grams: "20 g valkosipuli" was saved as 20 cloves. Only 1 to 6 g is still read as a miscounted number of pieces
- Integration 0.2.12: when a recipe is not found, Assist says you can import it in the Recipes app, instead of trying an import it has no access to

## 2.10.9

- Saving a product change, such as "Always read X as Y" on the fix sheet, now shows in the add-on log. Only routine GET polls and static files stay hidden when debug is off

## 2.10.8

- Removed the Scraper address option (`scraper_url`) and the Scraper proxy. Nothing has used them since 2.8.0, and the add-on no longer looks for a Scraper add-on every 30 seconds when none is installed. A saved `scraper_url` is ignored; nothing to change

## 2.10.7

- An ingredient amount the AI writes as text (1,5, ½, 2-3) no longer makes the whole import fail
- Printing a recipe with a large photo no longer fails with status code 413
- Integration 0.2.11: the action descriptions in Home Assistant's actions page and automation editor match what the actions do: recipe search matches names only (not ingredients), and importing from a URL returns the new recipe's id, name and skipped lines, and can take several minutes

## 2.10.6

- A re-import that finishes after you opened another recipe no longer jumps back to the re-imported one: it refreshes only if that recipe is still open, and "Updating" shows only on the recipe being re-imported
- An import no longer reports failure when only the picture could not be linked. The recipe was already saved, so tapping Import again saved a second copy; now it counts as imported, without the picture, and the add-on log says why

## 2.10.5

- Security: recipe steps imported from a web page are shown as plain text. Before, HTML in a step was put into the page as it was and could run code inside Home Assistant
- A stalled Storage call gives up after 30 seconds instead of holding up imports, and Storage errors say Storage's own reason instead of only a URL
- When stock cannot be checked, ingredients show as unknown (grey) with a note, instead of all showing as missing
- The "What's new" popup appears again: the changelog is now part of the image build
- Integration 0.2.9: Assist's recipe errors say why (the add-on's own reason, or that it timed out) instead of coming back empty. The setup form finds the add-on installed from the store and fills in its real address; the fallback address is now `http://0a9ed235-recipes:8100` instead of one that never answered

## 2.10.4

- When adding a recipe to the shopping list or removing a recipe fails, the message says why instead of only "Could not add to the shopping list" or "Could not remove the recipe"
- Integration 0.2.8: `ha_recipes.scrape_url` waits up to 10 minutes, as long as the add-on allows, instead of giving up after 2 minutes while the add-on goes on and saves the recipe (a retry then saved it twice). A failed import reports the add-on's own reason

## 2.10.3

- Security: axios updated in the app (lockfile only)

## 2.10.2

- A page with no readable ingredients (a cookie or login wall, for example) is no longer saved as an empty recipe. The import stops with a message saying what was missing
- An import that cannot be used no longer leaves new products behind in Storage: the recipe is checked before its ingredients are sent there
- Servings the AI wrote as a range ("4-6") or steps it returned in an odd shape no longer fail the import. The recipe is saved with the default 4 servings and the steps that are plain text
- A re-import that reads servings as a range ("4-6") no longer fails after the ingredients were already replaced; the recipe keeps its servings
- A wrong model name or a rejected API key fails right away with the provider's own message instead of after four tries. Rate limits, timeouts, connection problems and server errors are still retried
- Default models are now `gemini-3.6-flash` and `claude-haiku-5-5`. A model name already saved in the add-on configuration stays as it is; change it there if it names an older model

## 2.10.1

- Small gram amounts of powders, purées and the like stay grams on import: "10 g paprikajauhe", "5 g valkosipulijauhe", "30 g tomaattipyree" and "20 g kananmunankeltuainen" are no longer saved as pieces. Only the end of the name decides, so "keltasipuli" and "kananmuna" in grams still become pieces
- An ingredient with a non-numeric amount no longer fails the whole import

## 2.10.0

- Ingredients keep the variant the recipe asks for: "2 prk Valio ruokakermaa Kolme juustoa" now means the cheese-flavoured cream, with plain ruokakerma as a substitute. Flavour, form and preparation count; brand names do not
- A row covered only by a substitute stays orange and says so: "↺ using Ruokakerma · prefers Ruokakerma kolme juustoa"
- Fixing an ingredient offers three choices: any kind, prefer this variant, or exactly this
- Needs Storage 0.29.0. Existing recipes pick up preferred variants when re-imported

## 2.9.9

- Recipe import works with newer Claude models (5.x), which think before answering: the backend now reads the answer text instead of the first response block, and has more output room so thinking doesn't cut the answer short

## 2.9.8

- The whole interface is in English: Recipes and Sets tabs, Import, servings, Ingredients, Steps, "N missing", the cook, shopping-list and ingredient-fix dialogs, and all messages. Recipe, ingredient and product names stay in Finnish, and recipes in Finnish or Swedish still import as before

## 2.9.7

- Integration 0.2.2: the repository has a README, so HACS shows what Recipes does and how to set it up

## 2.9.6

- New icon and logo in the add-on store, part of one matching set across all GlitchyRee apps
- Integration 0.2.1: its own icon and logo on the Integrations page (Home Assistant 2026.3 or newer)

## 2.9.5

- An imported recipe takes its servings from the page's recipe data when it has them ("8 annosta" was read as 1 when the page showed the number only in its portion selector)

## 2.9.4

- Importing a recipe no longer creates a combined "Suola ja pippuri" ingredient: a to-taste line naming several seasonings ("suolaa ja pippuria", "salt, peppar och timjan") becomes one ingredient per seasoning, all showing the original line

## 2.9.3

- On a narrow phone the recipe link box no longer pushes the "Hae" button off the screen while a recipe is being fetched

## 2.9.2

- After cooking a recipe, its ingredient colours and the recipe cards' "puuttuu" counts update right away instead of showing the stock from before cooking

## 2.9.1

- Fix sheet: the amount must be a number (a decimal comma is fine); until it is, saving is off and a hint says why, instead of failing with an error
- Fix sheet: "Juuri tämä" also works without picking a variant, meaning exactly this ingredient, and an ingredient bound that way opens as it is, so saving it unchanged no longer turns it into "any variant"

## 2.9.0

- Recipe cards show ✓ when everything is in stock or "n puuttuu" for the missing ingredients, and cookable recipes come first. Requires HA-storage 0.27.0
- Tap an ingredient to fix it: pick the right ingredient by search, choose "any variant" or "exactly this", and correct the amount and unit. Saving can remember the recipe's word for it, so the next import and a re-import bind it right
- Ingredient rows show amounts with a decimal comma and, when you have only part of what is needed, how much you have ("on 1 dl")
- An import or re-import names the lines it could not read instead of dropping them silently
- Integration 0.2.0: `ha_recipes.suggest_from_stock` asks Storage, which counts stock under each ingredient, so "expiring only" finds recipes whose ingredients are generic items; each suggestion says which ingredients expire soon

## 2.8.2

- Milk of any fat level (täysmaito, kevytmaito, standardmjölk…) imports as plain milk, so a recipe finds the milk you have instead of asking for one fat level

## 2.8.1

- An ingredient given in kilograms keeps its kilograms: "1 kg potatis" no longer imports as 1 potato. Only an implausible gram amount of a countable item ("1 g lime") still becomes pieces

## 2.8.0

- Importing a recipe asks Storage which product each ingredient is: known words bind directly, the same ingredient in another language or spelling binds to the product you already have, and only a genuinely new ingredient becomes a new one; no more duplicate stubs or scraper products added for unknown ingredients. Requires HA-storage 0.26.0
- Package words (paket, burk, påse, purkki…) import as package units instead of grams, and every ingredient keeps its original line (shown when you hover it)
- An ingredient whose unit could not be read shows ⚠; to-taste ingredients show "maun mukaan"
- "↻ Päivitä ainekset lähteestä" re-imports a recipe's ingredients from its source page; the recipe, its picture and its instructions stay
- Removed the old ingredient matcher, stub creation, density estimation and scraper discovery (about 1,200 lines)

## 2.7.0

- "Lisää ostoslistalle" uses Storage's unit-aware shortfall: rows land on the ingredient itself in recipe units (3,5 dl) and pressing again does not double them; requires HA-storage 0.25.0
- Recipe import no longer changes a product's base unit to the recipe's unit (that silently reinterpreted existing stock)
- Ingredient stubs are created as concepts

## 2.6.1

- Integration 0.1.1: no more "Detected blocking call to load_verify_locations" warnings at Home Assistant startup. HTTP clients now reuse Home Assistant's pre-built SSL context instead of loading the certificate bundle inside the event loop

## 2.6.0

- Scraping Cloudflare-protected recipe sites (k-ruoka.fi) no longer fails with 403: set the new `flaresolverr_url` option (same FlareSolverr instance HA-scraper uses) and blocked pages are fetched through it automatically
- Without FlareSolverr configured, a Cloudflare block now gives a clear error instead of a bare HTTPError

## 2.5.1

- Deleting a set now asks "Poista setti?" instead of recipe wording

## 2.5.0

- New Setit tab: create named quick-add sets of products ("Taco night") and push them onto the shopping list with a checklist — items already in stock or already on the list start unchecked
- Sets are stored in HA-storage (requires HA-storage 0.24.0+) and are kept separate from recipes

## 2.4.1

- Post-scrape linker sweep now has a timeout so a stalled sweep cannot block future scrapes

## 2.4.0

- Ingredient availability now comes from Storage's new availability endpoint (recursive stock aggregation, pack sizes, staples)
- Recipe variants ("cheddar" under "Juusto") are created as tree nodes; bought SKUs link underneath them
- Pack-size conversions moved to Storage — created at product creation instead of scrape time
- Every scrape triggers Storage's linker sweep so products and recipes converge regardless of creation order

## 2.3.0
- Add a companion HACS integration (`ha_recipes`) exposing three response-returning services for conversational agents: `ha_recipes.search` (find saved recipes by name), `ha_recipes.scrape_url` (import a recipe from a web URL, returning the parsed recipe and Storage matches), and `ha_recipes.suggest_from_stock` (suggest recipes cookable right now from current Storage stock, with an optional expiring-only filter). The integration auto-discovers the Recipes and Storage add-ons via the Supervisor API; no entities are added.

## 2.2.12
- Recipe status calc now walks children stock for strict matches that landed on a top-level parent product (parent_id=null). The 2.2.11 scrape-time fix demoted those to loose, but pre-2.2.11 recipes are still stored as `specificity="strict"` and would have stayed red until re-scrape. This view-time change auto-recovers them. Strict-on-CHILD (parent_id != null) keeps the no-aggregation semantic — gouda still does not satisfy strict parmesan.

## 2.2.11
- Strict match now requires the AI's `specific` value to land on a real child product (parent_id ≠ null). When `specific` happens to equal a parent product's name (e.g. AI emits `specific="punasipuli"` and the catalog has parent `Punasipuli` with children like `Punasipuli 500g Suomi 2lk`), the match demotes to loose so child stock aggregates. Previously strict matches against a parent silently dropped all child stock from the status calculation. Re-import recipes to pick up the new binding.

## 2.2.10
- Matcher now prefers active products when multiple share the same name. Previously the first match won regardless of `active` flag, so inactive auto-stub products from earlier scrapes could preempt a user-curated active product carrying the same name. Falls back to inactive if no active candidate exists (preserves behaviour for catalogs that haven't been activated yet).
- Drop the 2.2.9 DIAG/recipestatus per-ingredient log scaffolding now that the inactive-product matching path is diagnosed and addressed.

## 2.2.9
- Diagnostic logging only. Adds `log.info("DIAG/recipestatus ...")` in `_get_recipe_detail` that dumps the matched product (id, name, parent, active), the recipe's needed amount/unit, the resolved stock (amount, unit, amount_opened), the child-stock-converted total, and the final status for every ingredient on each recipe view. Used to diagnose mis-bound stock-state cases (e.g. Punasipuli marked red despite being in stock). Will be removed in 2.2.10.

## 2.2.8
- Recipe instructions are now always extracted in English regardless of the source language. Ingredient names stay in Finnish (no change) and the recipe title stays in the source language (no change). The "OHJEET" section header is a frontend label and is unaffected. Re-import a recipe to refresh its instructions to English.

## 2.2.7
- Strip leading numbering ("1. ", "2) ", "3- ") from instruction strings after extraction. The summarize prompt asks Gemini to number steps so it preserves order, but the extract step carried those prefixes into the instructions array and the frontend's `<ol>` rendered them doubled ("1. 1. Sätt ugnen...").
- Remove the DIAG/summarize, DIAG/extract, and DIAG/childstub log scaffolding from 2.2.4/2.2.5 now that the variant pipeline is confirmed working end-to-end on the rabarberpaj recipe.

## 2.2.6
- Child-stub creation now sees inactive Group-master products. Previous releases passed only `_get_all_products()` (active-only) to the variant-stub function, but the matcher binds via `group_master_products` which also includes inactive auto-stubs from earlier scrapes. Result: every `specific` candidate was silently skipped with "matched product not in products list". The orchestrator now merges both pools by id before calling `_create_child_stubs_for_unmatched_specifics`, and refreshes both after creation.

## 2.2.5
- Child-stub creation now climbs to the grandparent when the matched product is itself a child product (e.g. `Sokeri` under `Makeutusaineet`), so the new variant stub (e.g. `Hillosokeri`) lands as a sibling rather than being silently rejected. Also adds `DIAG/childstub` logging at every decision point so the function's behaviour is observable in the supervisor log when iterating on variant handling.

## 2.2.4
- Diagnostic logging only. Adds `log.info("DIAG/summarize ...")` and `log.info("DIAG/extract ...")` around the AI scraping pipeline so we can see exactly what `_summarize_recipe` emits to disk and what `_extract_recipe_from_summary` produces (per-ingredient `name`, `specific`, `note`). Will be removed in 2.2.5 once the variant-preservation pipeline is confirmed working end-to-end.

## 2.2.3
- Auto-create child product stubs for recipe ingredients that match a parent loosely but name a non-interchangeable specific variant. 2.2.1 + 2.2.2 fixed the AI prompts so the extract step emits `specific="hillosokeri"` / `specific="vaniljasokeri"`, but the matcher's fall-back-to-parent path silently dropped the variant — no child product was ever created. Now `_create_child_stubs_for_unmatched_specifics` runs after AI matching and scraper discovery, creating an inactive child under the matched parent (e.g. `Hillosokeri` under `Sokeri`) and re-binding the ingredient as strict. Re-import affected recipes to see the new bindings.

## 2.2.2
- Variant preservation rules from 2.2.1 are now actually wired into the live recipe-scraping path. 2.2.1 updated `_translate_ingredients`, a function that the scraping pipeline does not call; the live path is `_summarize_recipe → _extract_recipe_from_summary`, and both prompts now recognise Swedish source words (syltsocker, vaniljsocker, vispgrädde, margarin, …) and emit the matching Finnish variants (hillosokeri, vaniljasokeri, vispikerma, margariini, …). Re-import affected recipes to refresh stored ingredients.

## 2.2.1
- Recipe ingredient translator now preserves non-interchangeable sugar, fat, flour, and dairy variants (syltsocker→hillosokeri, vaniljsocker→vaniljasokeri, florsocker→tomusokeri, vispgrädde→vispikerma, etc.) instead of collapsing them onto the plain generic product. Fixes recipes like Camillas bästa rabarberpaj where three Swedish sugar variants all bound to a single Finnish "sokeri" product.

## 2.2.0
- Ingredient matching now distinguishes **strict** ("recipe asked for parmesan, only parmesan counts") from **loose** ("any cheese is fine"). The summary/extract step preserves specific Finnish variant names (parmesan, gouda, juustoraaste, oliiviöljy, ruisjauho, spaghetti, basmati, …) in a new `specific` field, and the matcher prefers a same-named child product (returning `strict`) before falling back to the generic parent (returning `loose`). The AI matcher's candidate pool now includes children of group masters, not only the parents themselves, and emits the chosen specificity directly. Requires HA-Storage ≥ 0.12.3.
- Stock status in `_get_recipe_detail` skips child-stock aggregation for strict ingredients — a recipe asking for parmesan with only gouda on hand reports red, as expected. Shopping-list flow adds the specific child product (not the parent) for strict ingredients.
- New `tests/test_matching.py` covering the matcher's strict/loose decision tree.

## 2.1.0
- Add **🖨 Tulosta kuittipaperille** button in the recipe-detail overlay. POSTs the recipe (title, servings, ingredients, instructions, hero image as base64) to the new HA-print add-on for printing on an IP-connected 80mm thermal receipt printer (Xprinter XP-80T compatible). Image is rendered with Floyd-Steinberg dithering at 384px wide.
- Add `/api/print/` nginx proxy with auto-discovery of the HA-print add-on. Optional `print_url` config override.

## 2.0.1
- Add **"What's new"** popup — when you open Recipe after an update, a dismissable modal shows the changelog entries for every version released since your last visit. Markers persist per-browser via `localStorage` (`recipes_whatsnew_lastSeen`); first visit silently marks the current version as seen so users don't get a wall of historical changelog on first install

## 2.0.0
- **BREAKING**: dropped all "grocy" naming. Add-on slug `grocy_recipes` → `recipes`. Existing installations must be **uninstalled and reinstalled** — HA treats the renamed slug as a new add-on
- Repo renamed from `HA-grocy-recipes` to `HA-recipes` on GitHub (old URL still 301-redirects)
- Internal: inner dir `grocy_recipes/` → `recipes/`, s6 service dirs `grocy-recipes` → `recipes`, scraper auto-discovery now looks up `${REPO_PREFIX}-scraper` (matches the renamed HA-scraper 2.0.0)
- Docs: copilot-instructions cleaned of vestigial Grocy mentions
- Requires HA-scraper 2.0.0 (or compatible) for scraper proxying

## 1.6.0
- Feat: new "🍳 Tee resepti" button on recipe detail. Asks for servings, then deducts the matching ingredients from HA-Storage stock (FIFO) and queues any shortfall on the shopping list with a "Reseptistä: <name>" note
- Feat: result toast summarises what was deducted, what landed on the shopping list, and any ingredients with no unit-conversion path (so they can be fixed manually)
- Internal: requires HA-Storage 0.8.0 (new `POST /api/recipes/{id}/cook`). Calls HA-Storage directly — no Recipes backend changes

## 1.5.26
- `ai_provider` schema changed to dropdown (list) — renders as radio buttons in HA add-on options instead of free text

## 1.5.25
- Apply GlitchyRee design system: brand-orange recipe card hover/selected, cobalt primary "Hae" fetch and "Lisää ostoslistalle" buttons
- Add CSS design tokens at src/styles/design-tokens.css
- Self-hosted Space Grotesk / Inter / JetBrains Mono fonts
- Wire Tailwind theme.extend to expose brand.* / semantic.* / font-display utilities

## 1.5.24
- Fix: 422 error on recipe POST caused by AI returning `null` for `servings` — key exists with value `None` so `.get("servings", 4)` didn't fall back; now uses `or 4` coercion. Same guard added for ingredient `amount`.

## 1.5.23
- Fix: recipe instructions now rendered as a numbered list — each step is a separate line item instead of all steps joined into one unreadable text blob

## 1.5.22
- Fix: dedup substring match now uses word-boundary regex — prevents short ingredient names like "voi" (butter) from matching mid-word inside unrelated product names like "virvoitusjuoma"

## 1.5.21
- Fix: recipe stock status now includes inactive parent products in lookups — fixes all ingredients showing red after optimizer runs because parent products (active=0) were excluded from stock aggregation queries

## 1.5.20
- Fix: `/api/config` readiness check now provider-aware — correctly reports configured status for Ollama and Claude (was wrongly checking GEMINI_KEY for all providers)
- Stability: Storage health check now caps at 60 retries with degraded-state UI and manual retry button instead of silent infinite loop
- Stability: nginx proxy timeouts standardised — Storage API 120s read / 10s connect, file proxy 30s, scraper 120s, all with explicit connect timeouts

## 1.5.19
- Fix: `_resolve_unit_id("kpl")` now returns the actual kpl unit ID instead of None — directly fixes "1 lemon → 1 g" bug where countable items fell back to the product's default unit (grams)
- Fix: Stub products now use the ingredient's resolved unit (kpl for countable items) instead of always defaulting to Gramma (g)
- Fix: `_STANDARD_UNITS` key renamed from legacy `"description"` to `"abbreviation"` matching Storage API field
- Expanded `_COUNTABLE_KEYWORDS` from 20 to 40+ Finnish countable ingredients (fruits, vegetables, proteins, bread items)
- Raised `_fix_countable_units` threshold from 24 to 50 for broader safety net coverage
- Added deduplication safeguard before stub creation: normalized name matching + AI semantic matching against existing products to prevent duplicate stubs
- Strengthened AI prompts with more countable item examples, negative examples (weight-given items), and edge cases across all three languages

## 1.5.18
- Cleanup: removed stale Grocy references from backend docstrings and User-Agent strings

## 1.5.17
- All recipes now use the two-step summarize→extract pipeline regardless of JSON-LD — eliminates remaining cases where JSON-LD ingredient strings with parenthetical annotations (e.g. "2 ägg (ca 120 g)") caused wrong units

## 1.5.16
- Two-step recipe extraction: page is first summarized to strip parenthetical weight annotations (e.g. "2 ägg (ca 120 g)" → "2 ägg"), then structured JSON extracted from the clean summary — fixes "2 ägg → 2 g" bug
- Strengthened `_translate_ingredients` prompt: ignores parenthetical weight/calorie notes; maps "to taste" / "salta väl" / "maun mukaan" to amount=null, unit=null
- Post-processing safety net `_fix_countable_units()`: forces unit=kpl for known countable items (eggs, onions, potatoes, etc.) when AI returns g/kg with amount ≤ 24
- "To taste" ingredients now stored with amount=0; stock check shows green if any amount in stock, yellow if none — no longer stored as "1 unit"
- Frontend already hides amount/unit when amount_needed==0 — no display changes needed

## 1.5.15
- Recipe ingredient matching now restricted to products in the "Group master" product group (including inactive stubs) — resolves matching to specific branded products and eliminates duplicate stub creation when re-scraping the same recipe

## 1.5.14
- Recipe ingredient matching now always resolves to parent/category products (e.g. "Kananmunat") instead of specific brand variants — child products are excluded from the AI matching list so recipes reference the general category, not a particular brand

## 1.5.13
- Fix: AI ingredient parsing now correctly uses "kpl" for whole countable items with no unit (eggs/ägg, onion/lök, potato, etc.) instead of incorrectly inventing grams — both JSON-LD fast-path and full-page Gemini fallback updated

## 1.5.12
- Recipe stubs now created as inactive group-master parent products (product_group_id = "Group master", active = false)
- Stub parents are excluded from optimizer AI token budget and handled correctly by the group cleanup pass

## 1.5.11
- Persistent service health monitoring: background loop never stops; re-detects Storage/Scraper if they go down, reloads nginx only when URL changes

# Changelog

## 1.5.10
- Persistent service probing: if Storage addon is not found, retry every 5 s before starting (up to 100 s); if Scraper not found, retry every 30 s in background

## 1.5.9
- Fix Claude JSON parsing: add `_extract_json_text()` helper to extract JSON from
  markdown-fenced or prose-prefixed Claude responses; fixes "Expecting value" parse errors

## 1.5.8
- Add Claude AI provider support: `claude_api_key` + `claude_model` in config.json, run script, backend.py globals, `_call_claude_json()`, and `_call_ai_json()` dispatcher

## 1.5.7
- Recipe now has its own AI config (ai_provider, gemini_api_key, gemini_model,
  ollama_url, ollama_model) directly in addon config — no longer fetches from Storage
- Removed _fetch_ai_key_from_storage() — AI provider/key/model read from env vars at startup

## 1.5.6
- Fix startup log: now shows actual AI provider (gemini/ollama) and model/URL
  after fetching config from Storage instead of always logging "Gemini model: ..."

## 1.5.5
- Log AI token usage after every successful AI call:
  Gemini: prompt/output/total token counts; Ollama: prompt/output tokens + total duration (ms)

## 1.5.4
- Add Ollama support as an alternative AI provider for recipe scraping
- `_fetch_ai_key_from_storage()` now calls `/api/config/ai` and populates
  `AI_PROVIDER`, `OLLAMA_URL`, `OLLAMA_MODEL` globals
- Add `_call_ollama_json()` and `_call_ai_json()` dispatcher; all AI call sites
  now route to Gemini or Ollama based on the configured provider

## 1.5.3

- Fix Gemini DEADLINE_EXCEEDED timeouts when scraping recipes:
  - JSON-LD fast path: extract schema.org/Recipe structured data directly from page HTML (works for most modern recipe sites like koket.se, zeinaskitchen.se). Only a small focused Gemini call is needed for ingredient translation to Finnish — much faster and more reliable than sending full page text.
  - Full-page fallback text trimmed from 15,000 to 8,000 characters for sites without JSON-LD.
  - Retry backoff for DEADLINE_EXCEEDED/504 increased to 30 seconds (from 2–4 s).
  - Max retries increased from 3 to 4.
  - Client-side HTTP timeout increased from 120 s to 300 s.

## 1.5.2

- Fix recipe image duplication: filenames now include a random token to prevent collisions when recipe IDs are reused after factory reset
- Delete recipe image file from Storage when a recipe is deleted
- Log image URLs during upload for easier debugging

## 1.5.1

- Fix API proxy: nginx static asset regex no longer intercepts /api/ image and file requests

## 1.5.0

- Auto-detect Storage URL from container hostname and Supervisor API
- storage_url config now optional (auto-detected when not set)
- Fix recipe image upload: resolve protocol-relative and relative URLs
- Validate Content-Type before uploading images (reject non-image responses)
- Pass actual content-type to Storage instead of hardcoded application/octet-stream

## 1.4.2

- Backend waits for Storage health check on startup before serving requests
- Frontend shows waiting state with spinner until Storage is reachable
- Renamed addon display name from "Grocy Recipes" to "Recipe"

## 1.4.1

- Fetch Gemini AI key from Storage addon (`GET /api/config/ai-key`) instead of requiring local config
- Local `gemini_api_key` and `gemini_model` are now optional overrides
- Retry logic (up to 30 attempts, 5s apart) for Storage connectivity on startup

## 1.4.0

- Replaced Grocy API with HA-Storage API
- Simplified recipe creation (single API call with ingredients)
- Simplified unit handling (single unit_id per product)
- Updated product field names
- Updated nginx proxy configuration

## 1.3.6

- Major performance improvement: recipe scraping reduced from ~3 min to ~45s
- Batch-translate all ingredient names to Finnish in one Gemini call instead of N sequential calls
- Parallel scraper discovery using ThreadPoolExecutor (max 4 concurrent searches)
- Skip stub products in package-size and density conversion analysis (eliminates primary 504 timeout cause)
- Skip redundant second AI match pass when no scraper discoveries succeed
- Graceful handling when grocy_scraper addon is unavailable (no longer blocks recipe creation)

## 1.3.5

- Propagate density conversions from parent products to all child products (Grocy does not inherit product-specific conversions)
- Self-healing density conversions: when a recipe uses a unit in a different domain (e.g., dl) than the matched product (e.g., kg), automatically create weight↔volume conversions via Gemini AI density estimation
- New `_ensure_density_conversions()` runs after product conversion setup during recipe scraping
- Adds `_derive_density_conversions()` to generate all weight↔volume pairs from a single primary density

## 1.3.3

- Fix "kananmuna" (egg) QU constraint error: count/piece units (kpl, st, pcs) now use the product's stock QU directly instead of resolving to a separate Kappale unit
- Fix scrape timeout: increase nginx backend proxy timeout from 180s to 600s to handle slow Gemini API calls
- Add 120s timeout to Gemini API client to prevent infinite hangs
- Handle BrokenPipeError gracefully when client disconnects during long scrapes

## 1.3.2

- Fix recipe ingredient creation failing with "Provided qu_id doesn't have a related conversion for that product"
- For products without a detectable package size (e.g. "Turskafile"), automatically update the product's default unit to the recipe unit (e.g. grams) instead of leaving it as Piece
- Products WITH detectable sizes (e.g. "Maito 1L") still use Piece as stock unit with AI-created conversions

## 1.3.1

- Wire up debug toggle: set `debug: true` in add-on config to enable verbose logging
- Suppress routine HTTP request logs (config/recipes polling) in normal mode — only important events shown
- Suppress nginx access logs for routine polling endpoints in normal mode
- Backend startup now logs debug mode status

## 1.3.0

- Automated unit handling: auto-create standard recipe units in Grocy (g, kg, dl, l, ml, tl, rkl, rs, kpl) and global conversions (1 l = 10 dl, 1 kg = 1000 g, etc.)
- Recipe positions now use correct units (e.g. "600 g" instead of "600 Piece")
- AI-powered product package size detection: Gemini analyses product names to create Grocy unit conversions (e.g. "Maito 1L" → 1 piece = 1 litre)
- Conversion-aware stock comparison: recipe amounts are compared against stock using unit conversions for accurate green/yellow/red status
- Smart shopping list: calculates purchase amounts in pieces using unit conversions (e.g. 8 dl milk → 1 piece)
- Ingredient display shows amount with unit (e.g. "Maito — 8 dl") instead of meaningless piece counts

## 1.2.3

- Fix stub product creation: include all required Grocy fields (qu_id_consume, qu_id_price, default_best_before_days) to prevent 400 errors

## 1.2.2

- Fix stub product creation: query valid QU and location IDs from Grocy instead of hardcoding ID 1
- Fix recipe position linking: fall back to first valid QU when product's qu_id_stock is invalid
- Add detailed error logging for failed recipe ingredient linking (shows Grocy response body)

## 1.2.1

- Fix recipe ingredient linking: use each product's own qu_id_stock for recipe positions instead of a global lookup that caused 400 errors

## 1.2.0

- Create stub parent products in Grocy for ingredients that cannot be found via scraper search, instead of failing the entire recipe
- Recipes now always save successfully even when some products are unavailable in grocery stores
- Fix product creation payload to match Grocy API requirements
- Fix recipe_id type conversion to prevent logging errors

## 1.1.1

- Add connection keep-alive heartbeat to prevent Cloudflare 524 timeout when page is open for extended periods
- Show reconnect banner with reload button when connection is lost

## 1.1.0

- Fix multilingual recipe support: ingredient names are now always translated to Finnish regardless of recipe language (Swedish, English, etc.)
- Remove dangerous substring matching that caused false positives (e.g. "salt" matching "Lay's Chips Salted")
- Add AI-powered Finnish translation for scraper product discovery
- Improve AI ingredient matching with strict rules against brand-name false positives
- Re-run AI matching after product discovery for better results
- Multilingual household context: Swedish/Finnish/English input, Finnish products

## 1.0.1

- Fix recipe instructions rendering raw HTML tags instead of formatted text
- Add repository.json for HA Supervisor addon discovery

## 1.0.0

- Initial release
- AI-powered recipe scraping from URLs using Google Gemini
- Automatic ingredient matching to Grocy products (prefers parent products)
- Missing product discovery via grocy-scraper addon integration
- Recipe list with images and names
- Recipe detail view with stock status colors (green/yellow/red)
- Smart "Add to shopping list" with missing/all/opened options
- Auto-detection of grocy-scraper addon

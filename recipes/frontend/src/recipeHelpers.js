// Pure helpers for the recipe list badges, ingredient quantities and the
// ingredient fix sheet. No React or browser APIs, so `npm test` (node's
// built-in test runner) covers them.

// 3.5 + 'dl' -> '3,5 dl'; the same format as Storage's display text.
export function formatQty(amount, unit) {
  let text = Number(amount || 0).toFixed(2).replace(/0+$/, '').replace(/\.$/, '');
  if (text === '' || text === '-0') text = '0';
  text = text.replace('.', ',');
  return unit ? `${text} ${unit}` : text;
}

// List badge, or null when Storage has not counted (before 0.27.0) or the
// recipe has no ingredients. Missing ingredients count first; if nothing is
// missing, ingredients that are only partly in stock count as "N low"; a tick
// means everything is in stock. A missing yellow_count (an older Storage)
// gives a tick.
export function recipeBadge(recipe) {
  const missing = recipe?.missing_count;
  if (missing == null || !recipe.ingredient_count) return null;
  if (missing > 0) return { tone: 'missing', text: `${missing} missing` };
  if (recipe.yellow_count > 0) return { tone: 'low', text: `${recipe.yellow_count} low` };
  return { tone: 'ok', text: '✓' };
}

// Whether "Missing + opened" would add more than "Only missing": some
// ingredient needs more than its unopened packs hold while an opened pack has
// some of it. Storage's to-shopping then adds need - unopened for it instead
// of need - available. Not the row colour: a row is green when an opened pack
// easily covers the need, and yellow ones need not have an opened pack.
// `ratio` is the servings typed in the dialog divided by the recipe's own
// servings, so the need scales with what the user asked for.
export function usesOpenedPack(ingredients, ratio = 1) {
  return (ingredients || []).some((i) => {
    const unopened = i.available_unopened ?? 0;
    return i.amount_needed * ratio > unopened && (i.available ?? 0) > unopened;
  });
}

// "4 servings", "1 serving".
export function servingsText(n) {
  return `${n} serving${n !== 1 ? 's' : ''}`;
}

// The servings typed in a dialog, or undefined when the field is empty or
// unusable (Storage then uses the recipe's own servings).
export function servingsFromInput(text) {
  const n = Number(String(text).replace(',', '.'));
  return n > 0 && Number.isFinite(n) ? n : undefined;
}

// Cookable recipes first, then the fewest missing ingredients, then the fewest
// only partly in stock, then by name.
export function sortRecipes(recipes) {
  const rank = (r) => (r.missing_count == null || !r.ingredient_count
    ? Number.MAX_SAFE_INTEGER : r.missing_count);
  return [...recipes].sort((a, b) => rank(a) - rank(b)
    || ((a.yellow_count || 0) - (b.yellow_count || 0))
    || a.name.localeCompare(b.name, 'fi'));
}

// Colour of an ingredient row: in stock, partly in stock, unknown (Storage
// could not be asked; grey, so it does not read as missing) or missing.
export function ingredientRowClass(status) {
  if (status === 'green') return 'bg-brand-orange text-white';
  if (status === 'yellow') return 'bg-amber-900/40 text-amber-300';
  if (status === 'unknown') return 'bg-gray-700 text-gray-300';
  return 'bg-red-900/40 text-red-300';
}

// "1 dl in stock" for an ingredient that is only partly in stock.
export function haveText(ing) {
  if (ing.status !== 'yellow' || !(ing.amount_needed > 0)) return '';
  if (typeof ing.available !== 'number' || ing.available <= 0) return '';
  return `${ing.approx ? '≈' : ''}${formatQty(ing.available, ing.unit_abbrev || 'kpl')} in stock`;
}

// The word an import bound an ingredient by: the last part of its note
// ("hienonnettu — sipuli" -> "sipuli").
export function genericWord(note) {
  const parts = String(note || '').split(' — ');
  return parts[parts.length - 1].trim();
}

// Concepts whose name contains the query, names that start with it first.
export function searchConcepts(products, query, limit = 8) {
  const q = query.trim().toLocaleLowerCase('fi');
  if (q.length < 2) return [];
  const starts = (p) => (p.name.toLocaleLowerCase('fi').startsWith(q) ? 0 : 1);
  return products
    .filter((p) => p.kind === 'concept' && p.name.toLocaleLowerCase('fi').includes(q))
    .sort((a, b) => starts(a) - starts(b) || a.name.localeCompare(b.name, 'fi'))
    .slice(0, limit);
}

// A typed amount as a number ("2,5" -> 2.5; 0 means to taste), or null when
// it is not one.
export function parseAmount(text) {
  const t = String(text ?? '').trim().replace(',', '.');
  if (!/^\d+(\.\d+)?$/.test(t)) return null;
  return Number(t);
}

// Where the fix sheet starts: the ingredient's concept, the variant it is
// bound to, and how much that variant matters: any kind of the concept,
// the variant preferred (others are substitutes), or exactly it. An
// "exactly this" binding on a top-level ingredient has no variant but is
// still exact; preferring a top-level ingredient is just "any kind".
export function initialBinding(ingredient, products) {
  const bound = products.find((p) => p.id === ingredient.product_id);
  const mode = { strict: 'exact', prefer: 'prefer' }[ingredient.specificity] || 'any';
  if (mode !== 'any' && bound?.parent_id) {
    return { conceptId: bound.parent_id, variantId: bound.id, mode };
  }
  return { conceptId: ingredient.product_id, variantId: null, mode: mode === 'exact' ? 'exact' : 'any' };
}

// The ingredient update the fix sheet saves: any variant of the concept
// (loose), the chosen variant preferred, or exactly the chosen variant or
// the concept itself (strict). Preferring no variant is "any kind".
export function fixPayload({ conceptId, variantId, mode, amount, unitId }) {
  const specificity = mode === 'exact' ? 'strict' : (mode === 'prefer' && variantId ? 'prefer' : 'loose');
  return {
    product_id: (specificity !== 'loose' && variantId) || conceptId,
    amount: parseAmount(amount),
    unit_id: unitId,
    specificity,
    needs_review: false,
  };
}

// The hint on a row whose preferred variant is missing but whose substitute
// covers it: "using Ruokakerma · prefers Ruokakerma kolme juustoa".
export function substituteText(ing) {
  if (!ing?.substitute || !ing.fallback_name) return '';
  return `using ${ing.fallback_name} · prefers ${ing.preferred_name || ing.product_name}`;
}

// Remembering the word as an alias only helps when it is not the name itself.
export function shouldTeachAlias(word, conceptName) {
  return Boolean(word) && word.toLocaleLowerCase('fi') !== String(conceptName || '').toLocaleLowerCase('fi');
}

// True when a finished re-import should reload the recipe, i.e. the re-imported
// one is still the open one.
export function shouldRefreshAfterReimport(reimportedId, openId) {
  return openId != null && openId === reimportedId;
}

// Toast text for import lines Storage could not bind.
export function skippedText(skipped) {
  if (!skipped?.length) return '';
  const n = skipped.length;
  const shown = skipped.slice(0, 3).map((s) => `"${s}"`).join(', ');
  const rest = n - 3;
  const more = rest > 0 ? ` and ${rest} more` : '';
  return n === 1
    ? `Skipped 1 line that was not recognized: ${shown}`
    : `Skipped ${n} lines that were not recognized: ${shown}${more}`;
}

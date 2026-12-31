// Run with `npm test` (node's built-in test runner; no extra dependencies).
import test from 'node:test';
import assert from 'node:assert/strict';
import {
  fixPayload, formatQty, genericWord, haveText, ingredientRowClass, initialBinding, parseAmount, recipeBadge,
  searchConcepts, servingsFromInput, servingsText, shouldRefreshAfterReimport, shouldTeachAlias, skippedText, sortRecipes,
  substituteText, usesOpenedPack,
} from './recipeHelpers.js';

test('quantities use a decimal comma like Storage', () => {
  assert.equal(formatQty(3.5, 'dl'), '3,5 dl');
  assert.equal(formatQty(2, null), '2');
  assert.equal(formatQty(0.333, 'kg'), '0,33 kg');
});

test('badges: tick when everything is in stock, count of missing otherwise', () => {
  assert.deepEqual(recipeBadge({ ingredient_count: 4, missing_count: 0 }), { tone: 'ok', text: '✓' });
  assert.deepEqual(recipeBadge({ ingredient_count: 4, missing_count: 2 }), { tone: 'missing', text: '2 missing' });
  assert.equal(recipeBadge({ ingredient_count: 0, missing_count: 0 }), null);
  assert.equal(recipeBadge({ ingredient_count: null, missing_count: null }), null);
});

test('badges: "N low" when nothing is missing but ingredients are only partly in stock', () => {
  assert.deepEqual(recipeBadge({ ingredient_count: 4, missing_count: 0, yellow_count: 4 }),
    { tone: 'low', text: '4 low' });
  // Missing wins over partly in stock.
  assert.deepEqual(recipeBadge({ ingredient_count: 4, missing_count: 1, yellow_count: 3 }),
    { tone: 'missing', text: '1 missing' });
  // An older Storage sends no yellow_count: the badge stays a tick.
  assert.deepEqual(recipeBadge({ ingredient_count: 4, missing_count: 0 }), { tone: 'ok', text: '✓' });
  assert.deepEqual(recipeBadge({ ingredient_count: 4, missing_count: 0, yellow_count: 0 }),
    { tone: 'ok', text: '✓' });
  assert.deepEqual(recipeBadge({ ingredient_count: 4, missing_count: 0, yellow_count: null }),
    { tone: 'ok', text: '✓' });
});

test('servings read "N servings", singular for one', () => {
  assert.equal(servingsText(4), '4 servings');
  assert.equal(servingsText(1), '1 serving');
});

test('the servings typed for the shopping list', () => {
  assert.equal(servingsFromInput('8'), 8);
  assert.equal(servingsFromInput('1,5'), 1.5);
  assert.equal(servingsFromInput(''), undefined);
  assert.equal(servingsFromInput('0'), undefined);
  assert.equal(servingsFromInput('-2'), undefined);
  assert.equal(servingsFromInput('abc'), undefined);
});

test('cookable recipes sort first, then fewest missing, then by name', () => {
  const sorted = sortRecipes([
    { name: 'Öljy', ingredient_count: 2, missing_count: 1 },
    { name: 'Ahven', ingredient_count: 2, missing_count: 3 },
    { name: 'Pulla', ingredient_count: 5, missing_count: 0 },
    { name: 'Vanha', ingredient_count: null, missing_count: null },
    { name: 'Kakku', ingredient_count: 3, missing_count: 0 },
  ]);
  assert.deepEqual(sorted.map((r) => r.name), ['Kakku', 'Pulla', 'Öljy', 'Ahven', 'Vanha']);
});

test('equally cookable recipes sort by fewest partly stocked ingredients', () => {
  const sorted = sortRecipes([
    { name: 'Apple pie', ingredient_count: 5, missing_count: 0, yellow_count: 4 },
    { name: 'Carbonara', ingredient_count: 5, missing_count: 0, yellow_count: 0 },
    { name: 'Dal', ingredient_count: 5, missing_count: 0, yellow_count: 1 },
    { name: 'Borscht', ingredient_count: 5, missing_count: 1 },
  ]);
  assert.deepEqual(sorted.map((r) => r.name), ['Carbonara', 'Dal', 'Apple pie', 'Borscht']);
});

test('a partly stocked ingredient says how much there is', () => {
  assert.equal(haveText({ status: 'yellow', amount_needed: 3, available: 1, unit_abbrev: 'dl' }), '1 dl in stock');
  assert.equal(haveText({ status: 'yellow', amount_needed: 300, available: 120.5, approx: true, unit_abbrev: 'g' }),
    '≈120,5 g in stock');
  assert.equal(haveText({ status: 'green', amount_needed: 1, available: 4, unit_abbrev: 'kpl' }), '');
  assert.equal(haveText({ status: 'yellow', amount_needed: 1, available: 0, unit_abbrev: 'kpl' }), '');
});

test('the generic word is the last part of the note', () => {
  assert.equal(genericWord('hienonnettu — sipuli'), 'sipuli');
  assert.equal(genericWord('kerma'), 'kerma');
  assert.equal(genericWord(''), '');
});

test('concept search finds concepts only, names starting with the query first', () => {
  const products = [
    { id: 1, name: 'Ruokakerma', kind: 'concept' },
    { id: 2, name: 'Kerma', kind: 'concept' },
    { id: 3, name: 'Kermaviili Valio', kind: 'sku' },
    { id: 4, name: 'Kermajuusto', kind: 'concept' },
  ];
  assert.deepEqual(searchConcepts(products, 'kerma').map((p) => p.id), [2, 4, 1]);
  assert.deepEqual(searchConcepts(products, 'k'), []);
});

test('saving binds the concept loosely, a variant preferred, or exactly one', () => {
  assert.deepEqual(fixPayload({ conceptId: 5, variantId: null, mode: 'any', amount: '2,5', unitId: 3 }),
    { product_id: 5, amount: 2.5, unit_id: 3, specificity: 'loose', needs_review: false });
  assert.deepEqual(fixPayload({ conceptId: 5, variantId: 9, mode: 'exact', amount: 1, unitId: 3 }),
    { product_id: 9, amount: 1, unit_id: 3, specificity: 'strict', needs_review: false });
  assert.deepEqual(fixPayload({ conceptId: 5, variantId: null, mode: 'exact', amount: '0', unitId: 3 }),
    { product_id: 5, amount: 0, unit_id: 3, specificity: 'strict', needs_review: false });
  assert.deepEqual(fixPayload({ conceptId: 5, variantId: 9, mode: 'prefer', amount: 2, unitId: 3 }),
    { product_id: 9, amount: 2, unit_id: 3, specificity: 'prefer', needs_review: false });
  // Preferring the concept itself is the same as "any kind".
  assert.deepEqual(fixPayload({ conceptId: 5, variantId: null, mode: 'prefer', amount: 2, unitId: 3 }),
    { product_id: 5, amount: 2, unit_id: 3, specificity: 'loose', needs_review: false });
});

test('amounts take a decimal comma; anything else is not an amount', () => {
  assert.equal(parseAmount('2,5'), 2.5);
  assert.equal(parseAmount(' 3 '), 3);
  assert.equal(parseAmount('0'), 0);
  assert.equal(parseAmount(''), null);
  assert.equal(parseAmount('2 tl'), null);
  assert.equal(parseAmount('-1'), null);
});

test('the sheet starts from the current binding, "exactly this" on a top-level ingredient included', () => {
  const products = [
    { id: 1, name: 'Kerma', kind: 'concept', parent_id: null },
    { id: 2, name: 'Ruokakerma', kind: 'concept', parent_id: 1 },
    { id: 3, name: 'Kanaliemi', kind: 'concept', parent_id: null },
  ];
  assert.deepEqual(initialBinding({ product_id: 2, specificity: 'strict' }, products),
    { conceptId: 1, variantId: 2, mode: 'exact' });
  assert.deepEqual(initialBinding({ product_id: 3, specificity: 'strict' }, products),
    { conceptId: 3, variantId: null, mode: 'exact' });
  assert.deepEqual(initialBinding({ product_id: 1, specificity: 'loose' }, products),
    { conceptId: 1, variantId: null, mode: 'any' });
  assert.deepEqual(initialBinding({ product_id: 2, specificity: 'prefer' }, products),
    { conceptId: 1, variantId: 2, mode: 'prefer' });
  assert.deepEqual(initialBinding({ product_id: 3, specificity: 'prefer' }, products),
    { conceptId: 3, variantId: null, mode: 'any' });
});

test('a substitute row names what is used and what the recipe prefers', () => {
  assert.equal(substituteText({ substitute: true, fallback_name: 'Ruokakerma',
    preferred_name: 'Ruokakerma kolme juustoa' }), 'using Ruokakerma · prefers Ruokakerma kolme juustoa');
  assert.equal(substituteText({ substitute: false, fallback_name: 'Ruokakerma' }), '');
  assert.equal(substituteText({}), '');
});

test('an alias is taught only when the word differs from the concept name', () => {
  assert.equal(shouldTeachAlias('grädde', 'Kerma'), true);
  assert.equal(shouldTeachAlias('kerma', 'Kerma'), false);
  assert.equal(shouldTeachAlias('', 'Kerma'), false);
});

test('skipped import lines are named, three at most', () => {
  assert.equal(skippedText([]), '');
  assert.equal(skippedText(['1 st ???']), 'Skipped 1 line that was not recognized: "1 st ???"');
  assert.equal(skippedText(['a', 'b', 'c', 'd']),
    'Skipped 4 lines that were not recognized: "a", "b", "c" and 1 more');
});

test('a finished re-import reloads only its own recipe, while it is still open', () => {
  assert.equal(shouldRefreshAfterReimport(7, 7), true);
  assert.equal(shouldRefreshAfterReimport(7, 8), false);
  assert.equal(shouldRefreshAfterReimport(7, null), false);
  assert.equal(shouldRefreshAfterReimport(7, undefined), false);
});

test('ingredient rows: unknown stock is grey, not red like missing', () => {
  assert.match(ingredientRowClass('green'), /brand-orange/);
  assert.match(ingredientRowClass('yellow'), /amber/);
  assert.match(ingredientRowClass('red'), /red/);
  assert.doesNotMatch(ingredientRowClass('unknown'), /red|amber|orange|emerald/);
  assert.match(ingredientRowClass('unknown'), /gray/);
});

test('"Missing + opened" shows when an opened pack covers part of a need', () => {
  // Green row: 2 dl needed, only an opened 1 l pack at home.
  assert.equal(usesOpenedPack([{ status: 'green', amount_needed: 2, available: 10, available_unopened: 0 }]), true);
  // Yellow row with no opened pack: both buttons would add the same.
  assert.equal(usesOpenedPack([{ status: 'yellow', amount_needed: 6, available: 4, available_unopened: 4 }]), false);
  // Unopened packs cover the need; red row; staple (available null); no rows.
  assert.equal(usesOpenedPack([{ amount_needed: 2, available: 15, available_unopened: 5 }]), false);
  assert.equal(usesOpenedPack([{ status: 'red', amount_needed: 2, available: 0, available_unopened: 0 }]), false);
  assert.equal(usesOpenedPack([{ amount_needed: 2, available: null, available_unopened: 0 }]), false);
  assert.equal(usesOpenedPack(undefined), false);
});

test('usesOpenedPack scales the need by the servings ratio', () => {
  // Double the servings need 4 dl, more than the unopened 3: the opened pack matters.
  assert.equal(usesOpenedPack([{ amount_needed: 2, available: 8, available_unopened: 3 }], 2), true);
  // Half the servings need 1 dl, which the unopened 1 dl covers.
  assert.equal(usesOpenedPack([{ amount_needed: 2, available: 10, available_unopened: 1 }], 0.5), false);
  // No ratio: unchanged, ratio 1.
  assert.equal(usesOpenedPack([{ amount_needed: 2, available: 8, available_unopened: 3 }]), false);
  assert.equal(usesOpenedPack([{ amount_needed: 2, available: 10, available_unopened: 1 }]), true);
});

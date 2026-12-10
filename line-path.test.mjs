import assert from 'node:assert/strict';
import { test } from 'node:test';
import { buildMeander, scaleRel, scheduleSegments } from './line-path.js';

test('scaleRel scales every coordinate', () => {
  assert.equal(scaleRel('h10 v-4 q13,0 13,-13', 2), 'h20v-8q26 0 26 -26');
});

test('scaleRel mirrors x and leaves y alone', () => {
  assert.equal(scaleRel('h10 l-9,-32 c1,2 3,4 5,6', 1, true), 'h-10l9 -32c-1 2 -3 4 -5 6');
});

test('scaleRel refuses arcs, whose flags cannot be scaled', () => {
  assert.throws(() => scaleRel('a5,5 0 0 1 5,5', 2));
});

const bump = { x: 100, width: 20, scale: 1, d: 'h10 v-5 h10' };
const runs = [
  { y: 100, shapes: [bump] },
  { y: 400, shapes: [bump] },
  { y: 700, shapes: [] },
];
const frame = { left: 10, right: 310, radius: 20, startX: -5 };

test('the first run enters from startX and stops one radius before the right edge', () => {
  const [first] = buildMeander({ runs, ...frame });
  assert.equal(first.d, 'M-5,100H100h10v-5h10H290');
});

test('odd runs travel right to left and enter shapes from their right side, mirrored', () => {
  const segments = buildMeander({ runs, ...frame });
  assert.equal(segments[2].d, 'H120h-10v-5h-10H30');
});

test('turns go down the edge the run ended on', () => {
  const segments = buildMeander({ runs, ...frame });
  assert.equal(segments[1].d, 'q20,0 20,20V380q0,20 -20,20');
  assert.equal(segments[3].d, 'q-20,0 -20,20V680q0,20 20,20');
});

test('the last run ends on the edge itself', () => {
  const segments = buildMeander({ runs, ...frame });
  assert.equal(segments.at(-1).d, 'H310');
});

test('the corner radius shrinks when two runs are close', () => {
  const close = [{ y: 100, shapes: [] }, { y: 110, shapes: [] }];
  const [first, turn] = buildMeander({ runs: close, ...frame });
  assert.equal(first.d, 'M-5,100H305');
  assert.equal(turn.d, 'q5,0 5,5V105q0,5 -5,5');
});

test('runs visible before any scroll are scheduled at 0', () => {
  const plan = scheduleSegments(buildMeander({ runs, ...frame }), { viewport: 500, maxScroll: 1000 });
  assert.deepEqual(plan.slice(0, 3).map((s) => [s.start, s.end]), [[0, 0], [0, 0], [0, 0]]);
});

test('later segments follow each other and never pass maxScroll', () => {
  const plan = scheduleSegments(buildMeander({ runs, ...frame }), { viewport: 500, maxScroll: 300 });
  assert.deepEqual(plan.slice(3).map((s) => [s.start, s.end]), [[0, 175], [175, 300]]);
});

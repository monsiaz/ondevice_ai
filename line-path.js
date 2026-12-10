const AXES = { h: 'x', v: 'y', l: 'xy', t: 'xy', q: 'xyxy', s: 'xyxy', c: 'xyxyxy' };

const round = (n) => Math.round(n * 100) / 100;

/** Scales a relative path fragment (h v l t q s c). `mirror` flips it left to right. */
export function scaleRel(d, scale, mirror = false) {
  return d.replace(/([a-z])([^a-z]*)/gi, (_, command, args) => {
    const axes = AXES[command];
    if (!axes) throw new Error(`Unsupported path command "${command}"`);
    const numbers = args.match(/-?\d*\.?\d+/g) ?? [];
    const scaled = numbers.map((n, i) => {
      const flip = mirror && axes[i % axes.length] === 'x' ? -1 : 1;
      return round(Number(n) * scale * flip);
    });
    return command + scaled.join(' ');
  });
}

function runPath(run, fromX, toX) {
  const leftToRight = toX > fromX;
  const shapes = [...run.shapes].sort((a, b) => (leftToRight ? a.x - b.x : b.x - a.x));
  const bumps = shapes.map((shape) => {
    const entry = leftToRight ? shape.x : shape.x + shape.width;
    return `H${round(entry)}${scaleRel(shape.d, shape.scale, !leftToRight)}`;
  });
  return `${bumps.join('')}H${round(toX)}`;
}

/**
 * One line through every run: left to right, down the right edge, back right to left,
 * down the left edge, and so on. Returns the path as ordered segments.
 */
export function buildMeander({ runs, left, right, radius, startX }) {
  const segments = [];
  runs.forEach((run, i) => {
    const leftToRight = i % 2 === 0;
    const next = runs[i + 1];
    const r = next ? Math.min(radius, (next.y - run.y) / 2) : 0;
    const edge = leftToRight ? right : left;
    const inward = leftToRight ? -r : r;
    const from = i === 0 ? startX : leftToRight ? left + r : right - r;
    const move = i === 0 ? `M${round(startX)},${round(run.y)}` : '';
    segments.push({ kind: 'run', run: i, y: run.y, d: move + runPath(run, from, edge + inward) });
    if (next) {
      const corner = round(r);
      const out = leftToRight ? corner : -corner;
      segments.push({
        kind: 'turn',
        y: next.y,
        d: `q${out},0 ${out},${corner}V${round(next.y - r)}q0,${corner} ${-out},${corner}`,
      });
    }
  });
  return segments;
}

/**
 * Gives each segment a start and end scroll position, so the pen reaches a run
 * when that run sits `penLine` of the way down the viewport. Runs visible before
 * any scroll end at 0.
 */
export function scheduleSegments(segments, { viewport, maxScroll, penLine = 0.7, lead = 0.25 }) {
  const reach = (y) => (y < viewport ? 0 : Math.min(maxScroll, y - viewport * penLine));
  let clock = 0;
  return segments.map((segment) => {
    const start = clock;
    const target = segment.kind === 'run' ? reach(segment.y) : reach(segment.y) - viewport * lead;
    clock = Math.max(clock, target);
    return { ...segment, start, end: clock };
  });
}

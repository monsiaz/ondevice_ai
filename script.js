import { buildMeander, scheduleSegments } from './line-path.js';

const { gsap, ScrollTrigger, DrawSVGPlugin } = window;
const root = document.documentElement;

function createLine() {
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  svg.setAttribute('class', 'line');
  svg.setAttribute('aria-hidden', 'true');
  svg.innerHTML = '<path class="line-path"/><circle class="line-tip"/>';
  document.body.append(svg);
  return { path: svg.firstChild, tip: svg.lastChild };
}

function measureRuns() {
  return gsap.utils.toArray('.run').map((run) => {
    const box = run.getBoundingClientRect();
    return {
      left: box.left,
      right: box.right,
      y: box.bottom + window.scrollY,
      details: gsap.utils.toArray('.shape-detail', run),
      shapes: gsap.utils.toArray('.shape', run).map((shape) => {
        const { left, width } = shape.getBoundingClientRect();
        return {
          x: left,
          width,
          scale: width / shape.viewBox.baseVal.width,
          d: shape.querySelector('.shape-main').getAttribute('d').replace(/^M[^a-z]+/i, ''),
        };
      }),
    };
  });
}

// Lays the path over the page and returns its segments with their lengths and scroll timing.
function layLine({ path, tip }) {
  const runs = measureRuns();
  const stroke = parseFloat(getComputedStyle(path).strokeWidth);
  const segments = buildMeander({
    runs,
    left: runs[0].left,
    right: runs[0].right,
    radius: stroke * 8,
    startX: -stroke,
  });
  let d = '';
  const lengths = segments.map((segment) => {
    d += segment.d;
    path.setAttribute('d', d);
    return path.getTotalLength();
  });
  tip.setAttribute('r', stroke * 1.5);
  const total = lengths.at(-1);
  const timing = { viewport: window.innerHeight, maxScroll: ScrollTrigger.maxScroll(window) };
  return scheduleSegments(segments, timing).map((segment, i) => ({
    ...segment,
    from: `0% ${((lengths[i - 1] ?? 0) / total) * 100}%`,
    to: `0% ${(lengths[i] / total) * 100}%`,
    details: segment.kind === 'run' ? runs[segment.run].details : [],
  }));
}

function animateLine(line, { intro }) {
  const { path, tip } = line;
  const plan = layLine(line);
  const opening = plan.filter((segment) => segment.end === 0);
  const scrolled = plan.filter((segment) => segment.end > 0);
  const openingDetails = opening.flatMap((segment) => segment.details);
  const openingEnd = opening.at(-1)?.to ?? '0% 0%';
  let scrub;

  const placeTip = () => {
    const [, drawn] = DrawSVGPlugin.getPosition(path);
    const point = path.getPointAtLength(drawn);
    gsap.set(tip, { x: point.x, y: point.y });
  };

  const followScroll = () => {
    if (!scrolled.length) return;
    scrub = gsap.timeline({
      defaults: { ease: 'none' },
      onUpdate: placeTip,
      scrollTrigger: { start: 0, end: scrolled.at(-1).end, scrub: 0.5 },
    });
    scrolled.forEach((segment) => {
      const span = Math.max(segment.end - segment.start, 0.01);
      scrub.fromTo(
        path,
        { drawSVG: segment.from },
        { drawSVG: segment.to, duration: span, immediateRender: false },
        segment.start,
      );
      if (segment.details.length) {
        scrub.to(
          segment.details,
          { drawSVG: '100%', duration: span / 4, stagger: { amount: span / 4 } },
          segment.start + span / 2,
        );
      }
    });
    if (!intro) scrub.progress(scrub.scrollTrigger.progress);
  };

  const details = gsap.utils.toArray('.shape-detail');
  if (details.length) gsap.set(details, { drawSVG: '0%' });
  root.classList.add('line-on');

  let opener;
  if (intro && window.scrollY < 4) {
    gsap.set(path, { drawSVG: '0% 0%' });
    opener = gsap
      .timeline({ onUpdate: placeTip, onComplete: followScroll })
      .to(path, { drawSVG: openingEnd, duration: 1.6, ease: 'power2.inOut' })
      .add(wipeIn('.figure'), 0.85);
    if (openingDetails.length) {
      opener.to(openingDetails, { drawSVG: '100%', duration: 0.6, stagger: 0.08, ease: 'power2.out' }, '-=0.5');
    }
  } else {
    if (openingDetails.length) gsap.set(openingDetails, { drawSVG: '100%' });
    gsap.set(path, { drawSVG: openingEnd });
    placeTip();
    followScroll();
  }

  return () => {
    opener?.progress(1).kill();
    scrub?.scrollTrigger.kill();
    scrub?.kill();
    if (details.length) gsap.set(details, { clearProps: 'all' });
  };
}

// Uncovers an element from left to right by sliding its clipping box over it.
function wipeIn(selector) {
  const wipe = gsap.timeline({ defaults: { duration: 0.5, ease: 'power1.inOut' } });
  gsap.utils.toArray(selector).forEach((box) => {
    wipe.fromTo(box, { xPercent: -100 }, { xPercent: 0 }, 0);
    wipe.fromTo(box.firstElementChild, { xPercent: 100 }, { xPercent: 0 }, 0);
  });
  return wipe;
}

function revealText() {
  ScrollTrigger.batch('[data-reveal]', {
    start: 'top 90%',
    once: true,
    onEnter: (batch) =>
      gsap.fromTo(
        batch,
        { autoAlpha: 0, y: 20 },
        { autoAlpha: 1, y: 0, duration: 0.8, ease: 'power3.out', stagger: 0.07 },
      ),
  });
}

function start() {
  gsap.registerPlugin(ScrollTrigger, DrawSVGPlugin);
  const line = createLine();

  gsap.matchMedia().add(
    { reduce: '(prefers-reduced-motion: reduce)', motion: '(prefers-reduced-motion: no-preference)' },
    ({ conditions }) => {
      if (conditions.reduce) {
        const drawWhole = () => {
          layLine(line);
          const end = line.path.getPointAtLength(line.path.getTotalLength());
          gsap.set(line.tip, { x: end.x, y: end.y });
        };
        drawWhole();
        root.classList.add('line-on');
        window.addEventListener('resize', drawWhole);
        return () => window.removeEventListener('resize', drawWhole);
      }

      revealText();
      let stop = animateLine(line, { intro: true });
      let width = window.innerWidth;
      const relay = gsap
        .delayedCall(0.25, () => {
          stop();
          stop = animateLine(line, { intro: false });
        })
        .pause();
      const onResize = () => {
        // Mobile browsers resize the viewport height while scrolling; only a new width moves the line.
        if (window.innerWidth === width) return;
        width = window.innerWidth;
        relay.restart(true);
      };
      window.addEventListener('resize', onResize);
      return () => {
        window.removeEventListener('resize', onResize);
        stop();
      };
    },
  );
}

if (gsap && ScrollTrigger && DrawSVGPlugin && document.querySelector('.run')) {
  start();
} else {
  root.classList.remove('js');
}

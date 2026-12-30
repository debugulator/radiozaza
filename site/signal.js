// Moves the ZA-ZA line on computers with a mouse.
// The page opens lit, long enough to read the name. Then the signal dies: the letters go flat and the section goes dark.
// Hovering the section brings it back. Phones, tablets and anyone who asks for less motion keep the still, lit page.

const LIT_SECONDS = 1.8; // how long the name shows before the signal dies
const FADE_OUT = 0.9;
const FADE_IN = 0.7;

const MID = 165; // the height of the flat line
const LEFT = 62; // where the letters start and end
const RIGHT = 1006;

// The corners of the line, the same as in index.html.
const CORNERS = [
  [-900, 165], [62, 165], [98, 17], [282, 17], [98, 313], [282, 313], [372, 17], [462, 313], [494, 165],
  [574, 165], [610, 17], [794, 17], [610, 313], [794, 313], [884, 17], [974, 313], [1006, 165], [3600, 165],
];

/** Splits the line into short steps. flatX is where each step sits once the whole line is flat. */
function steps() {
  const out = [{ x: CORNERS[0][0], y: CORNERS[0][1], along: 0 }];
  let along = 0;
  for (let i = 1; i < CORNERS.length; i++) {
    const [ax, ay] = CORNERS[i - 1];
    const [bx, by] = CORNERS[i];
    const length = Math.hypot(bx - ax, by - ay);
    const count = ay === by && ay === MID ? 1 : Math.ceil(length / 12);
    for (let j = 1; j <= count; j++) {
      const q = j / count;
      out.push({ x: ax + (bx - ax) * q, y: ay + (by - ay) * q, along: along + length * q });
    }
    along += length;
  }
  const first = LEFT - CORNERS[0][0];
  const last = along - (CORNERS.at(-1)[0] - RIGHT);
  for (const p of out) {
    const inWord = p.along >= first && p.along <= last;
    p.flatX = inWord ? LEFT + ((RIGHT - LEFT) * (p.along - first)) / (last - first) : p.x;
  }
  return out;
}

const clamp = v => Math.max(0, Math.min(1, v));
const smooth = v => clamp(v) ** 2 * (3 - 2 * clamp(v));

const sky = document.getElementById("sky");
const line = document.getElementById("line");
const mouse = matchMedia("(hover: hover) and (pointer: fine) and (min-width: 701px)");
const still = matchMedia("(prefers-reduced-motion: reduce)");
const points = steps();
const drawn = line.getAttribute("d");

let hovered = false;
let quiet = 0; // 0 is the letters, 1 is a flat line
let hold = LIT_SECONDS;
let frame = 0;

const moves = () => mouse.matches && !still.matches;

function draw() {
  // Silence arrives from the right, and the letters come back from the left.
  const at = p => smooth(quiet * 1.7 - 0.7 * clamp((RIGHT - p.x) / (RIGHT - LEFT)));
  line.setAttribute(
    "d",
    quiet === 0
      ? drawn
      : "M" + points.map(p => `${(p.x + (p.flatX - p.x) * at(p)).toFixed(1)} ${(p.y + (MID - p.y) * at(p)).toFixed(1)}`).join("L"),
  );
  sky.classList.toggle("off", quiet > (hovered ? 0.86 : 0.5));
}

/** Runs until nothing is moving, then stops. */
function run() {
  if (frame || !moves()) return;
  let last = performance.now();
  const tick = now => {
    const seconds = Math.min(0.05, Math.max(0, now - last) / 1000);
    last = now;
    const goal = hovered ? 0 : 1;
    if (!hovered && hold > 0) hold -= seconds;
    else {
      quiet = hovered ? Math.max(0, quiet - seconds / FADE_IN) : Math.min(1, quiet + seconds / FADE_OUT);
      draw();
    }
    frame = quiet === goal ? 0 : requestAnimationFrame(tick);
  };
  frame = requestAnimationFrame(tick);
}

function start() {
  cancelAnimationFrame(frame);
  frame = 0;
  quiet = 0;
  hold = LIT_SECONDS;
  draw();
  run();
}

function hover(on) {
  hovered = on;
  hold = 0;
  run();
}

// Browsers report a "hover" for a mouse that was already resting there when the page opened.
// Waiting for it to really move means those visitors still see the signal die.
let was = null;
addEventListener("pointermove", e => {
  const moved = was && (was.x !== e.screenX || was.y !== e.screenY);
  was = { x: e.screenX, y: e.screenY };
  if (moved && !hovered && sky.contains(e.target)) hover(true);
});
sky.addEventListener("pointerleave", () => {
  if (hovered) hover(false);
});
mouse.addEventListener("change", start);
still.addEventListener("change", start);
start();

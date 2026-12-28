/* P9, chapter 14: the energy of one photon wanders over 49 pigments with a trap in the middle; see figure.yaml. */
chbFigure("antenna-to-trap", (function () {
  var W = 480, H = 340, LEAF = "#3F8F4A", STAR = "#B45309", DONE = "#15803D", GREY = "#6B7280", SIDE = 7, TRAP = [3, 3];
  // one walk between neighbours, simulated in Python (seed 2688): it meets the trap after 13 jumps, and if nothing holds it there it goes on
  var WALK = [[0, 5], [0, 4], [1, 4], [0, 4], [0, 3], [0, 2], [0, 1], [1, 1], [2, 1], [3, 1], [3, 2], [2, 2], [2, 3], [3, 3], [4, 3], [3, 3], [3, 2], [3, 1], [3, 0], [4, 0], [5, 0], [5, 1], [5, 2]];
  var MEET = 13, LAST = WALK.length - 1;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, hex, bold) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (hex ? ink("fill", hex) : "") + (bold ? ";font-weight:700" : "") + '">' + s + "</text>"; }
  function open(v) { return v.trap < 0.5; }
  function jumps(v) { return Math.max(0, Math.min(open(v) ? MEET : LAST, Math.round(v.n))); }
  function px(p) { return 58 + 38 * p[0]; }
  function py(p) { return 290 - 38 * p[1]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = jumps(v), seen = {}, k, p = WALK[n], say;
      for (k = 0; k <= n; k++) seen[WALK[k].join()] = 1;
      if (n === 0) say = "start";
      else if (open(v)) say = n === MEET ? "caught" : "wander";
      else say = n === LAST ? "heat" : n >= MEET ? "past" : "wander";
      return { jumps: n, pigments: Object.keys(seen).length, away: Math.abs(p[0] - TRAP[0]) + Math.abs(p[1] - TRAP[1]), say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = jumps(v), q = WALK[n], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, j, trap = open(v) ? DONE : GREY;
      for (i = 0; i < SIDE; i++) for (j = 0; j < SIDE; j++) {
        if (i === TRAP[0] && j === TRAP[1]) continue;
        out.push('<circle cx="' + px([i, j]) + '" cy="' + py([i, j]) + '" r="9" style="fill-opacity:.4;stroke-width:1.3;' + ink("fill", LEAF) + ";" + ink("stroke", LEAF) + '"/>');
      }
      out.push('<rect x="' + (px(TRAP) - 14) + '" y="' + (py(TRAP) - 14) + '" width="28" height="28" rx="3" style="fill-opacity:.4;stroke-width:3;' + ink("fill", trap) + ";" + ink("stroke", trap) + '"/>');
      out.push('<path d="M22 28L' + (px(WALK[0]) - 8) + " " + (py(WALK[0]) - 15) + '" style="fill:none;stroke-width:3;' + ink("stroke", "#B91C1C") + '"/>');
      out.push('<polygon points="53,88 42.5,79 53,73.5" style="' + ink("fill", "#B91C1C") + '"/>');
      out.push(word(34, 26, vi ? "một photon đỏ" : "a red photon", "start", "#B91C1C"));
      if (n) out.push('<path d="M' + WALK.slice(0, n + 1).map(function (p) { return px(p) + " " + py(p); }).join("L") + '" stroke-linejoin="round" stroke-linecap="round" style="fill:none;stroke-width:4;' + ink("stroke", STAR) + '"/>');
      if (m.say === "heat") {
        out.push('<path d="M' + px(q) + " " + py(q) + 'q8 -14 16 -5t16 -5t16 -5t16 -5t16 -5" style="fill:none;stroke-width:3;' + ink("stroke", GREY) + '"/>');
        out.push('<polygon points="' + (px(q) + 92) + "," + (py(q) - 28) + " " + (px(q) + 78) + "," + (py(q) - 32) + " " + (px(q) + 82) + "," + (py(q) - 18) + '" style="' + ink("fill", GREY) + '"/>');
        out.push(word(px(q) + 98, py(q) - 26, vi ? "nhiệt" : "heat", "start", GREY, true));
      }
      out.push('<circle cx="' + px(q) + '" cy="' + py(q) + '" r="' + (m.say === "heat" ? 7 : 10) + '" style="stroke-width:2;stroke:var(--paper, #fff);' + ink("fill", STAR) + '"/>');
      out.push(word(320, 70, open(v) ? (vi ? "bẫy mở" : "the trap is open") : (vi ? "bẫy bận" : "the trap is busy"), "start", trap, true));
      out.push(word(320, 100, (vi ? "số bước nhảy: " : "jumps: ") + t.num(n, 0), "start", STAR));
      if (m.say === "caught") out.push(word(320, 130, vi ? "một electron đi" : "an electron moves", "start", DONE, true));
      return out.join("");
    },
  };
})());

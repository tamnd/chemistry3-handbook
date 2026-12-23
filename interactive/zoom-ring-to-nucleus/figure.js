/* S13, chapter 2: a round frame that gets ten times narrower with each step, from a gold ring to the nucleus of one gold atom. All
   widths are true to scale but for the dots of the electrons, which mark places. See figure.yaml. */
chbFigure("zoom-ring-to-nucleus", (function () {
  var W = 400, H = 260, CX = 200, CY = 130, R = 118, ATOM = 2.57e-7, NUCLEUS = 1.404e-11, GOLD = "#C8961E", PLUS = "#BE123C", BLUE = "#1D4ED8", INK = "#5A6470";

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function disc(x, y, r, style) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r.toFixed(2) + '" style="' + style + '"/>'; }
  /* The same places each time: a small generator with a fixed seed. */
  function places(n, reach, seed) {
    var out = [], s = seed, i, a, q;
    function next() { s = (s * 16807) % 2147483647; return s / 2147483647; }
    for (i = 0; i < n; i++) { q = reach * Math.pow(next(), 0.7); a = 2 * Math.PI * next(); out.push([CX + q * Math.cos(a), CY + q * Math.sin(a)]); }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var frame = 30 * Math.pow(10, -v.steps), k = v.steps;
      return { atoms: Math.round(frame / ATOM), nuclei: Math.round(frame / NUCLEUS), say: k === 0 ? "ring" : k < 6 ? "gold" : k < 8 ? "atoms" : k === 8 ? "atom" : k < 11 ? "inside" : k === 11 ? "dot" : "nucleus" };
    },
    draw: function (v, m) {
      var k = v.steps, px = 2 * R / (30 * Math.pow(10, -k)), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, j, x, y, r, n;
      if (k === 0) out.push('<circle cx="' + CX + '" cy="' + CY + '" r="' + (9 * px).toFixed(1) + '" fill="none" stroke-width="' + (2 * px).toFixed(1) + '" style="' + ink("stroke", GOLD) + '"/>');
      else if (k < 6) out.push(disc(CX, CY, R, ink("fill", GOLD, 70)));
      else if (k === 6) {
        /* More than a hundred atoms side by side: one cell of the pattern, and the browser lays it. */
        r = ATOM * px / 2; y = Math.sqrt(3) * r;
        out.push('<pattern id="zoom-ring-atoms" patternUnits="userSpaceOnUse" x="' + CX + '" y="' + CY + '" width="' + (2 * r).toFixed(4) + '" height="' + (2 * y).toFixed(4) + '">');
        [[0, 0], [2 * r, 0], [r, y], [0, 2 * y], [2 * r, 2 * y]].forEach(function (p) { out.push('<circle cx="' + p[0].toFixed(3) + '" cy="' + p[1].toFixed(3) + '" r="' + (0.9 * r).toFixed(3) + '" style="' + ink("fill", GOLD, 70) + '"/>'); });
        out.push('</pattern><circle cx="' + CX + '" cy="' + CY + '" r="' + R + '" fill="url(#zoom-ring-atoms)"/>');
      } else if (k < 8) {
        r = ATOM * px / 2; n = Math.ceil(R / r);
        for (i = -n; i <= n; i++) for (j = -n; j <= n; j++) {
          x = 2 * r * (i + (Math.abs(j) % 2) / 2); y = Math.sqrt(3) * r * j;
          if (Math.sqrt(x * x + y * y) < R - r) out.push(disc(CX + x, CY + y, 0.94 * r, ink("fill", GOLD, 70)));
        }
      } else {
        n = k === 8 ? 300 : k === 9 ? 24 : k === 10 ? 3 : 0;
        if (k === 8) out.push(disc(CX, CY, ATOM * px / 2, ink("fill", BLUE, 10)));
        places(n, k === 8 ? ATOM * px / 2 : R - 6, 11).forEach(function (p) { out.push(disc(p[0], p[1], 1.6, ink("fill", BLUE))); });
        if (NUCLEUS * px > 2) out.push(disc(CX, CY, NUCLEUS * px / 2, ink("fill", PLUS)));
      }
      out.push('<circle cx="' + CX + '" cy="' + CY + '" r="' + R + '" fill="none" stroke-width="2" style="' + ink("stroke", INK) + '"/>');
      return out.join("");
    },
  };
})());

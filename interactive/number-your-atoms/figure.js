/* Q1, chapter 12: a molecule with four atoms, its table of zeros and ones, and its levels with four electrons. The numbers x are the
   eigenvalues of the table (Jacobi's method). See figure.yaml. */
chbFigure("number-your-atoms", (function () {

  var W = 460, H = 262, PAIRS = [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]], KEYS = ["b12", "b13", "b14", "b23", "b24", "b34"];
  var AT = [[38, 82], [122, 82], [122, 166], [38, 166]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function bar(x1, y1, x2, y2, hex, w) { return line("", x1, y1, x2, y2, ' stroke-width="' + w + '" ' + ink("stroke", hex)); }
  // One electron on a level: an arrow up (d = -1) or down (d = 1).
  function spin(x, y, d) {
    return bar(x, y + 9, x, y - 9, "#111827", 1.4) + bar(x, y + 9 * d, x - 3, y + 4 * d, "#111827", 1.4) + bar(x, y + 9 * d, x + 3, y + 4 * d, "#111827", 1.4);
  }
  // Equal levels side by side, from the lowest up: [{x, of, put}]. A group shares its electrons, one in each before the first pair.
  function shelves(x, electrons) {
    var out = [], left = electrons;
    x.forEach(function (v) {
      var g = out[out.length - 1];
      if (g && Math.abs(g.x - v) < 1e-7) g.of += 1; else out.push({ x: v, of: 1 });
    });
    out.forEach(function (g) { g.put = Math.min(left, 2 * g.of); left -= g.put; });
    return out;
  }
  function total(gs) { return gs.reduce(function (s, g) { return s + g.x * g.put; }, 0) + 0; }
  // The levels around the height mid. A larger x is drawn lower, because beta is negative.
  function ladder(gs, x0, mid, unit, w, t) {
    var out = [];
    gs.forEach(function (g) {
      var y = mid + unit * g.x, i, cx, first = x0 - (g.of * (w + 6) - 6) / 2;
      for (i = 0; i < g.of; i++) {
        cx = first + i * (w + 6) + w / 2;
        out.push(bar(cx - w / 2, y, cx + w / 2, y, g.put ? "#111827" : "#6B7280", g.put ? 2.6 : 1.6));
        if (g.put > i) out.push(spin(cx - 4, y, -1));
        if (g.put > g.of + i) out.push(spin(cx + 4, y, 1));
      }
      out.push(text("num", first + g.of * (w + 6), y + 4, t.num(g.x, Math.abs(g.x - Math.round(g.x)) < 1e-9 ? 0 : 3), "start"));
    });
    return out.join("");
  }
  function table(v) {
    var a = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]];
    PAIRS.forEach(function (p, i) { if (v[KEYS[i]] >= 0.5) a[p[0]][p[1]] = a[p[1]][p[0]] = 1; });
    return a;
  }
  function eigen(a) {
    var m = a.map(function (r) { return r.slice(); }), round, p, q, k;
    for (round = 0; round < 30; round++) for (p = 0; p < 3; p++) for (q = p + 1; q < 4; q++) {
      if (Math.abs(m[p][q]) < 1e-15) continue;
      var h = (m[q][q] - m[p][p]) / (2 * m[p][q]), t = (h < 0 ? -1 : 1) / (Math.abs(h) + Math.sqrt(h * h + 1)), c = 1 / Math.sqrt(t * t + 1), s = t * c, u, w;
      for (k = 0; k < 4; k++) { u = m[k][p]; w = m[k][q]; m[k][p] = c * u - s * w; m[k][q] = s * u + c * w; }
      for (k = 0; k < 4; k++) { u = m[p][k]; w = m[q][k]; m[p][k] = c * u - s * w; m[q][k] = s * u + c * w; }
    }
    return [0, 1, 2, 3].map(function (i) { return Math.abs(m[i][i]) < 1e-12 ? 0 : m[i][i]; }).sort(function (x, y) { return y - x; });
  }
  function whole(a) {
    var seen = [0], i;
    for (i = 0; i < seen.length; i++) a[seen[i]].forEach(function (one, j) { if (one && seen.indexOf(j) < 0) seen.push(j); });
    return seen.length === 4;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = table(v), x = eigen(a), n = 0;
      PAIRS.forEach(function (p) { n += a[p[0]][p[1]]; });
      return {
        lines: n, first: x[0], sum: total(shelves(x, 4)),
        say: n === 0 ? "none" : !whole(a) ? "pieces" : n === 6 ? "all" : Math.abs(x[1] - x[2]) < 1e-7 ? "halves" : Math.abs(x[1]) < 1e-7 ? "idle" : "full",
      };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", a = table(v), gs = shelves(eigen(a), 4), cell = 24, x0 = 186, y0 = 76, i, j;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", 80, 24, vi ? "phân tử" : "the molecule"), text("lab", x0 + 2 * cell, 24, vi ? "bảng" : "the table"), text("lab", 372, 24, vi ? "các mức, theo <tspan font-style=\"italic\">x</tspan>" : "the levels, as <tspan font-style=\"italic\">x</tspan>"));
      PAIRS.forEach(function (p) {
        if (a[p[0]][p[1]]) out.push(bar(AT[p[0]][0], AT[p[0]][1], AT[p[1]][0], AT[p[1]][1], "#111827", 2.4));
      });
      AT.forEach(function (p, k) {
        out.push('<circle r="12" ' + ink("fill", "#4B5563") + ' cx="' + p[0] + '" cy="' + p[1] + '"/>', text("num", p[0], p[1] + 4.5, String(k + 1), "middle", ' style="fill:#fff;font-size:13px"'));
      });
      for (i = 0; i < 4; i++) {
        out.push(text("num", x0 - 10, y0 + cell * (i + 0.5) + 4, String(i + 1), "middle", ' style="fill:#BE123C"'), text("num", x0 + cell * (i + 0.5), y0 - 7, String(i + 1), "middle", ' style="fill:#BE123C"'));
        for (j = 0; j < 4; j++) {
          out.push('<rect x="' + (x0 + cell * j) + '" y="' + (y0 + cell * i) + '" width="' + cell + '" height="' + cell + '" fill="#2563EB" fill-opacity="' + (a[i][j] ? 0.22 : 0) + '" stroke="#9CA3AF" stroke-width="0.8"/>');
          out.push(text("num", x0 + cell * (j + 0.5), y0 + cell * (i + 0.5) + 4.5, String(a[i][j]), "middle"));
        }
      }
      out.push(line("grid", 306, 118, 328, 118, ' stroke-dasharray="4 3"'), text("num", 300, 122, "α", "end"));
      out.push(ladder(gs, 372, 118, 36, 24, t));
      return out.join("");
    },
  };
})());

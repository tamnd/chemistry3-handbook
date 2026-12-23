/* Q1, chapter 12: electrons go one by one into the levels of a ring, x = 2 cos(2 pi j/N), and the bars give the sum of x. See figure.yaml. */
chbFigure("fill-the-ring", (function () {

  var W = 460, H = 262, L = 236, X1 = 446, B = 214, HEX = "#7C3AED";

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
  function single(g) { return g.put <= g.of ? g.put : 2 * g.of - g.put; }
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
  function levels(n) {
    var x = [], j;
    for (j = 0; j < n; j++) x.push(2 * Math.cos(2 * Math.PI * j / n));
    return x.map(function (a) { return Math.abs(a) < 1e-12 ? 0 : a; }).sort(function (a, b) { return b - a; });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.n), e = Math.round(v.e), put = Math.min(e, 2 * n), gs = shelves(levels(n), put), alone = gs.reduce(function (s, g) { return s + single(g); }, 0);
      return { sum: put === 2 * n ? 0 : total(gs), alone: alone, say: e === 0 ? "none" : e > 2 * n ? "over" : e === 2 * n ? "brim" : alone === 2 ? "pair" : alone === 1 ? "one" : "closed" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", n = Math.round(v.n), put = Math.min(Math.round(v.e), 2 * n), x = levels(n), i, s, w = (X1 - L) / 17, h = 16;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(line("grid", 26, 122, 56, 122, ' stroke-dasharray="4 3"'), text("num", 20, 126, "α", "end"), ladder(shelves(x, put), 100, 122, 45, 30, t));
      out.push(text("lab", 100, 254, (vi ? "vòng " : "ring of ") + n));
      [0, 2, 4, 6, 8, 10].forEach(function (k) { out.push(line(k ? "grid" : "axis", L, B - h * k, X1, B - h * k), text("num", L - 6, B - h * k + 4, String(k), "end")); });
      for (i = 0; i <= 2 * n; i++) {
        s = i === 2 * n ? 0 : total(shelves(x, i));
        out.push('<rect fill-opacity="' + (i === put ? 1 : 0.28) + '" ' + ink("fill", HEX) + ' x="' + t.f2(L + (i + 0.14) * w) + '" y="' + t.f2(B - h * s) + '" width="' + t.f2(0.72 * w) + '" height="' + t.f2(Math.max(h * s, i === put ? 2 : 0)) + '"/>');
        if (i % 2 === 0) out.push(text("num", L + (i + 0.5) * w, B + 15, String(i)));
      }
      out.push(text("lab", L - 14, 34, vi ? "tổng của <tspan font-style=\"italic\">x</tspan>" : "sum of <tspan font-style=\"italic\">x</tspan>", "start"), text("lab", X1, B + 34, vi ? "số electron" : "number of electrons", "end"));
      return out.join("");
    },
  };
})());

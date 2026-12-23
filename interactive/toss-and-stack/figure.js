/* A2, chapter 3: molecules with two chlorine atoms, drawn by chance; see figure.yaml. The random rule is that of Park and Miller, as in
   figs/A2/_a2_03.py. */
chbFigure("toss-and-stack", (function () {
  var W = 400, H = 200, MASS = "#B45309", X0 = 46, X1 = 384, TOP = 34, FOOT = 152;
  function paint(kind, hex, part, mix) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " " + part + "%, " + mix + ')"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function Y(h, top) { return FOOT - (FOOT - TOP) * h / top; }
  function bar(x, h, top, wide) {
    return '<rect x="' + (x - wide / 2).toFixed(2) + '" y="' + Y(h, top).toFixed(2) + '" width="' + wide + '" height="' + (FOOT - Y(h, top)).toFixed(2) + '" ' +
      paint("fill", MASS, 82, "var(--ink, #1a1a1a)") + "/>";
  }
  function frame(marks, top, t) {
    var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
    marks.forEach(function (h) {
      out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(Y(h, top)) + '" y2="' + t.f2(Y(h, top)) + '"/>');
      out.push(text("num", X0 - 6, Y(h, top) + 3.5, h, "end"));
    });
    out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + FOOT + '" y2="' + FOOT + '"/>');
    out.push('<line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + FOOT + '" y2="' + (TOP - 6) + '"/>');
    return out;
  }
  var STAGES = [0, 10, 100, 1000, 10000], HEAVY = 0.2424, kept = {};
  function run(r) {
    if (kept[r]) return kept[r];
    var x = 7919 * r + 13, i, k, seen = [0, 0, 0], all = {};
    for (i = 0; i < 20; i++) x = x * 16807 % 2147483647;
    for (i = 1; i <= 10000; i++) {
      x = x * 16807 % 2147483647; k = x < HEAVY * 2147483647 ? 1 : 0;
      x = x * 16807 % 2147483647; k += x < HEAVY * 2147483647 ? 1 : 0;
      seen[k]++;
      if (STAGES.indexOf(i) > 0) all[i] = seen.slice();
    }
    return (kept[r] = all);
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = STAGES[v.stage], s = run(v.run)[n];
      return { light: 100 * s[0] / n, mixed: 100 * s[1] / n, heavy: 100 * s[2] / n, say: ["", "ten", "hundred", "thousand", "many"][v.stage] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = frame([0, 20, 40, 60, 80, 100], 100, t), goal = [(1 - HEAVY) * (1 - HEAVY), 2 * HEAVY * (1 - HEAVY), HEAVY * HEAVY];
      [m.light, m.mixed, m.heavy].forEach(function (h, j) {
        var x = X0 + (X1 - X0) * (j + 0.5) / 3, y = Y(100 * goal[j], 100);
        out.push(bar(x, h, 100, 44));
        out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="6" stroke-width="3.6" ' + 'fill="none" stroke="#ffffff" style="stroke:var(--paper, #ffffff)"/>');
        out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="6" stroke-width="1.6" fill="none" stroke="#1a1a1a" style="stroke:var(--ink, #1a1a1a)"/>');
        out.push(text("num", x + 28, Math.min(y, Y(h, 100)) - 2, t.num(h, 1) + " %", "start"));
        out.push(text("num", x, FOOT + 15, j));
      });
      out.push(text("lab", (X0 + X1) / 2, FOOT + 34, vi ? "số nguyên tử chlorine nặng trong phân tử" : "number of heavy chlorine atoms in the molecule"));
      out.push(text("lab", 6, 16, vi ? "% số phân tử, vòng tròn: giá trị tính được" : "% of the molecules, rings: computed", "start"));
      return out.join("");
    }
  };
})());

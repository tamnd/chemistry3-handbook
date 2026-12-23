/* A1, chapter 3: a base in an open bottle, and what two indicators say about it day by day; see figure.yaml. */
chbFigure("age-of-a-base", (function () {
  var W = 440, H = 270, LEFT = 176, RIGHT = 424, TOP = 34, LOW = 218, LATE = "#B45309", EARLY = "#86198F";
  var STRENGTH = 100.6;                                                     // mmol of base in one litre
  var DAY = 1000 * 1.6e-5 * Math.PI * 0.02 * 0.02 / 4 * (425e-6 * 101325 / 8.314462 / 298.15) / 0.05 * 86400;      // mmol of carbon dioxide in a day

  function X(d) { return LEFT + (RIGHT - LEFT) * d / 60; }
  function Y(p) { return LOW - (LOW - TOP) * (p - 60) / 42; }
  function found(days, size) { return 100 - 100 * DAY * days / (STRENGTH * size); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function path(points, colour, w, dash) {
    return '<path fill="none" stroke-linejoin="round" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="5 4"' : "") + ' style="' + ink("stroke", colour) + '" d="M' +
      points.map(function (p) { return X(p[0]).toFixed(1) + " " + Y(p[1]).toFixed(1); }).join("L") + '"/>';
  }
  function spot(x, y, colour) { return '<circle cx="' + X(x).toFixed(1) + '" cy="' + Y(y).toFixed(1) + '" r="4.5" style="' + ink("fill", colour) + '"/>'; }
  function word(x, y, s, side, colour) {
    return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '"' + (colour ? ' style="' + ink("fill", colour) + '"' : "") + ">" + s + "</text>";
  }
  function tick(a, b, c, d) { return '<line class="axis" x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = found(v.days, v.size), gap = 100 - p;
      return { gas: DAY * v.days, early: p, late: 100, say: v.days === 0 ? "fresh" : gap < 0.12 ? "hidden" : gap < 5 ? "seen" : "far" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      // the bottle: its body grows with the volume, its neck stays the same
      var s = Math.pow(v.size / 5, 1 / 3), w = 104 * s, h = 120 * s, cx = 66, base = 238, top = base - h, half = w / 2;
      out.push('<rect x="' + (cx - half).toFixed(1) + '" y="' + (top + 0.18 * h).toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + (0.82 * h).toFixed(1) + '" fill="#F6D9B4" opacity="0.8"/>');
      out.push('<path class="axis" fill="none" d="M' + (cx - 9) + " " + (top - 38).toFixed(1) + "V" + (top - 12).toFixed(1) + "L" + (cx - half).toFixed(1) + " " + top.toFixed(1) + "V" + base + "H" + (cx + half).toFixed(1) +
        "V" + top.toFixed(1) + "L" + (cx + 9) + " " + (top - 12).toFixed(1) + "V" + (top - 38).toFixed(1) + '"/>');
      out.push(word(cx, base + 20, t.num(v.size, 2) + " L"));
      out.push(tick(LEFT, TOP - 8, LEFT, LOW), tick(LEFT, LOW, RIGHT + 6, LOW));
      for (k = 60; k <= 100; k += 10) out.push(tick(LEFT - 4, Y(k), LEFT, Y(k)), word(LEFT - 8, Y(k) + 4, String(k), "end"));
      for (k = 0; k <= 60; k += 10) out.push(tick(X(k), LOW, X(k), LOW + 4), word(X(k), LOW + 18, String(k)));
      out.push(word(LEFT - 26, 16, vi ? "base, % so với ngày đầu" : "base, % of the first day", "start"), word(RIGHT, LOW + 38, vi ? "số ngày không đậy nút" : "days without a stopper", "end"));
      out.push(path([[0, 100], [60, 100]], LATE, 2.6), path([[0, 100], [60, found(60, v.size)]], EARLY, 2.6, true));
      out.push(spot(v.days, 100, LATE), spot(v.days, m.early, EARLY));
      out.push(word(LEFT + 10, Y(66), "pH 4: " + t.num(100, 1) + " %", "start", LATE), word(LEFT + 10, Y(62), "pH " + t.num(8.3, 1) + ": " + t.num(m.early, 1) + " %", "start", EARLY));
      return out.join("");
    },
  };
})());

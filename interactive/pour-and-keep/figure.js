/* S15, chapter 9: the same 24 dots in more and more water. The words are in figure.yaml. The still twin is
   figs/S15/s15-09-pour-and-keep.py. */
chbFigure("pour-and-keep", (function () {
  var W = 400, H = 220, WATER = "#2E7DB8", DOT = "#B45309", MARK = "#0F6868", X = 110, HALF = 70, FLOOR = 196, A = 52, B = 36;
  // The place of each dot: x from the middle of the glass, and its height as a share of the depth.
  var DOTS = [[14, 0.05], [-3, 0.17], [-16, 0.27], [17, 0.38], [-1, 0.60], [15, 0.71], [-10, 0.82], [2, 0.95], [-56, 0.00], [-33, 0.21], [-61, 0.31], [-43, 0.41], [-53, 0.56], [-40, 0.73], [-62, 0.82], [-51, 0.95], [45, 0.05], [34, 0.25], [64, 0.25], [44, 0.46], [56, 0.54], [34, 0.75], [47, 0.82], [60, 0.92]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, col) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (col ? " " + ink("fill", col) : "") + '>' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function rect(x, y, w, h, hex, tint) {
    return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" rx="2" fill="' + hex + '" fill-opacity="' + tint + '" stroke-width="1" ' + ink("stroke", hex) + "/>";
  }
  function depth(volume) { return 0.4 * volume; }
  function height(d, volume) { return 4 + (depth(volume) - 8) * d[1]; }
  function inside(d, volume) { return Math.abs(d[0]) < A / 2 && height(d, volume) < B + 2; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var seen = DOTS.filter(function (d) { return inside(d, v.volume); }).length;
      return { dots: DOTS.length, share: Math.round(10 * 100 * DOTS.length / v.volume) / 10, seen: seen, say: v.volume === 100 ? "start" : v.volume === 400 ? "end" : "more" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", h = depth(v.volume), k;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + (X - HALF) + '" y="' + (FLOOR - h).toFixed(1) + '" width="' + 2 * HALF + '" height="' + h.toFixed(1) + '" fill="' + WATER + '" fill-opacity="0.18"/>');
      out.push(line("axis", X - HALF, FLOOR - h, X + HALF, FLOOR - h));
      out.push('<path fill="none" stroke-width="2" ' + ink("stroke", "#6B7280") + ' d="M' + (X - HALF) + " 18V" + FLOOR + "H" + (X + HALF) + 'V18"/>');
      for (k = 1; k <= 4; k++) out.push(line("axis", X - HALF, FLOOR - 40 * k, X - HALF + 7, FLOOR - 40 * k) + text("num", X - HALF - 5, FLOOR - 40 * k + 4, 100 * k, "end"));
      DOTS.forEach(function (d) {
        out.push('<circle cx="' + (X + d[0]) + '" cy="' + (FLOOR - height(d, v.volume)).toFixed(1) + '" r="3.6" ' + ink("fill", DOT) + "/>");
      });
      out.push('<rect x="' + (X - A / 2) + '" y="' + (FLOOR - 2 - B) + '" width="' + A + '" height="' + B + '" rx="2" fill="none" stroke-width="2" ' + ink("stroke", MARK) + "/>");
      out.push(text("num", X - HALF - 5, 14, "mL", "end"));
      // two bars: one stays, and one shrinks
      out.push(text("lab", 210, 46, vi ? "số chấm trong cả cốc" : "dots in the whole glass", "start"));
      out.push(rect(210, 54, 150, 22, DOT, 0.4) + text("lab", 368, 70, DOTS.length, "start"));
      out.push(text("lab", 210, 116, vi ? "số chấm trong mỗi 100\u00a0mL" : "dots for each 100\u00a0mL", "start"));
      out.push(rect(210, 124, 150 * m.share / DOTS.length, 22, MARK, 0.4) + text("lab", 218 + 150 * m.share / DOTS.length, 140, t.num(m.share, m.share % 1 ? 1 : 0), "start"));
      return out.join("");
    },
  };
})());

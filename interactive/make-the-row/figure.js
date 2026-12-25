/* P5, chapter 11: two equal springs with their floors d picometres apart, for the reduced mass of nitrogen (7.0015 u) and 2131 per centimetre.
   The dashed line stands at the length of the molecule, and the heights of the lines are the simple sum. The heights in the upper picture
   are to scale: one step is 0.264 eV. The still picture is figs/P5/p5-11-make-the-row.py. */
chbFigure("make-the-row", (function () {
  var W = 400, H = 372, C = 7.0015 * 2131 / 674305, STEP = 30, ION = "#57606B", OLD = "#64748B", ROW = "#7E22CE";
  function X(r) { return 200 + 7 * r; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, hex) {
    return '<text class="' + c + '"' + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' + (extra || "") + "/>";
  }
  function bowl(middle, floor, top, hex, width) {
    var d = [], k, r, wide = Math.sqrt((floor - top) / STEP / C);
    for (k = -40; k <= 40; k++) { r = wide * k / 40; d.push(X(middle + r).toFixed(1) + "," + (floor - STEP * C * r * r).toFixed(1)); }
    return '<polyline fill="none" stroke-width="' + width + '" style="' + ink("stroke", hex) + '" points="' + d.join(" ") + '"/>';
  }
  function share(mean, n) { var s = Math.exp(-mean), k; for (k = 1; k <= n; k++) s *= mean / k; return s; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = Math.abs(v.d) < 0.05 ? 0 : v.d, mean = C * d * d;
      return { mean: mean, first: 100 * Math.exp(-mean), tallest: Math.floor(mean), say: d === 0 ? "zero" : d < 0 ? "back" : mean < 1 ? "first" : "row" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k, w, y, h, d = Math.abs(v.d) < 0.05 ? 0 : v.d, side = d < 0 ? -1 : 1;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(bowl(0, 186, 150, OLD, 1.6) + bowl(d, 124, 14, ION, 2.4));
      for (k = 0; k < 3; k++) {
        y = 124 - STEP * (k + 0.5);
        w = Math.sqrt((k + 0.5) / C);
        out.push(line("ref", X(d - w), y, X(d + w), y));
      }
      out.push(line("", X(0), 192, X(0), 10, ' stroke-width="1.6" stroke-dasharray="5 4" style="stroke:var(--ink, #1a1a1a)"'));
      out.push('<circle cx="' + X(d).toFixed(1) + '" cy="124" r="4" style="' + ink("fill", ION) + '"/>');
      out.push(text("lab", side > 0 ? 8 : 392, 30, "ion", side > 0 ? "start" : "end", ION) + text("lab", side > 0 ? 8 : 392, 176, vi ? "phân tử" : "molecule", side > 0 ? "start" : "end", OLD));
      out.push(text("num", 200, 208, vi ? "độ dài của phân tử" : "length of the molecule"));
      for (k = 0; k <= 8; k++) {
        h = 110 * share(m.mean, k);
        if (h > 0.4) out.push(line("", 60 + 35 * k, 338, 60 + 35 * k, 338 - h, ' stroke-width="5" style="' + ink("stroke", ROW) + '"'));
        out.push(text("num", 60 + 35 * k, 353, t.num(k, 0)));
      }
      out.push(line("tick", 40, 338, 360, 338) + text("lab", 200, 370, vi ? "số bậc dao động của ion" : "steps left in the ion"));
      return out.join("");
    },
  };
})());

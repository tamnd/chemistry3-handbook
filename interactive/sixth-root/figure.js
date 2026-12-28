/* M2, chapter 10: the share of empty places against the pressure of oxygen on log paper, for empty places with two, one or no charge.
   The still twin is figs/M2/m2-10-air.py. */
chbFigure("sixth-root", (function () {
  var W = 460, H = 330, X = 74, Y = 262, DX = 40, DY = 48, WARM = "#C2410C", THREE = "#86198F";
  var UP = { "-": "\u207B", 0: "\u2070", 1: "\u00B9", 2: "\u00B2", 3: "\u00B3", 4: "\u2074", 5: "\u2075", 6: "\u2076", 7: "\u2077", 8: "\u2078", 9: "\u2079" };
  function ten(k) { return "10" + String(k).split("").map(function (c) { return UP[c]; }).join(""); }
  function px(p) { return X + DX * (p + 10); }
  function py(l) { return Y - DY * (l + 5.2); }
  function line(f, ink, dash) {
    return '<line x1="' + px(-10) + '" y1="' + py(f(-10)).toFixed(1) + '" x2="' + px(-2) + '" y2="' + py(f(-2)).toFixed(1) + '" style="stroke:' + ink + '" stroke-width="2.6"' + (dash ? ' stroke-dasharray="6 4"' : "") + "/>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var slope = 1 / (2 * v.q + 2), s = 1e-3 * Math.pow(10, (v.p + 6) * slope);
      return { share: s * 1e6, three: v.q * s * 1e6, ten: Math.pow(10, slope), say: s > 0.01 ? "crowded" : ["none", "one", "two"][v.q] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = "", k, slope = 1 / (2 * v.q + 2);
      function f(p) { return -3 + (p + 6) * slope; }
      function dot(l, ink) { return '<circle cx="' + px(v.p).toFixed(1) + '" cy="' + py(l).toFixed(1) + '" r="6" style="fill:' + ink + ';stroke:var(--bg, #fff)" stroke-width="1.5"/>'; }
      s += '<rect x="' + X + '" y="' + py(-0.8).toFixed(1) + '" width="' + 8 * DX + '" height="' + (py(-2) - py(-0.8)).toFixed(1) + '" style="fill:color-mix(in srgb, #6B7280 14%, var(--bg, #fff))"/>';
      for (k = -5; k <= -1; k++) s += '<line class="grid" x1="' + X + '" y1="' + py(k).toFixed(1) + '" x2="' + px(-2) + '" y2="' + py(k).toFixed(1) + '"/><text class="num" text-anchor="end" x="' + (X - 8) + '" y="' + (py(k) + 5).toFixed(1) + '">' + ten(k) + "</text>";
      for (k = -10; k <= -2; k += 2) s += '<line class="grid" x1="' + px(k) + '" y1="' + Y + '" x2="' + px(k) + '" y2="' + py(-0.8).toFixed(1) + '"/><text class="num" text-anchor="middle" x="' + px(k) + '" y="' + (Y + 20) + '">' + ten(k) + "</text>";
      if (v.q === 2) s += line(function (p) { return f(p) + Math.log(2) / Math.LN10; }, THREE, true) + dot(f(v.p) + Math.log(2) / Math.LN10, THREE);
      s += line(f, WARM, false) + dot(f(v.p), WARM);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + s +
        '<text class="lab" x="' + X + '" y="24">' + (vi ? "tỉ lệ chỗ trống của sắt" : "share of empty places for iron") + (v.q === 2 ? (vi ? "; nét đứt: Fe\u00B3\u207A" : "; broken line: Fe\u00B3\u207A") : "") + "</text>" +
        '<text class="lab" x="' + (X + 8) + '" y="' + (py(-0.8) + 17).toFixed(1) + '">' + (vi ? "quá đông" : "too crowded") + "</text>" +
        '<text class="lab" text-anchor="end" x="' + px(-2) + '" y="' + (Y + 44) + '">' + (vi ? "áp suất oxygen (bar)" : "pressure of oxygen (bar)") + "</text>";
    },
  };
})());

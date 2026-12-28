/* P9, chapter 13: how much of the sunlight can hydrogen keep, if the powder takes all light up to one wavelength; see figure.yaml. */
chbFigure("two-shares-side-by-side", (function () {
  var W = 460, H = 290, X0 = 46, X1 = 446, FOOT = 236, TOP = 40, BLUE = "#1D4ED8", GREEN = "#15803D";
  // Photons of the standard sunlight from 280 nm up to 350, 360, ... 800 nm, mmol for a square metre in a second.
  var SUM = [0.03848, 0.05418, 0.07367, 0.09502, 0.11539, 0.14023, 0.17932, 0.22099, 0.26318, 0.30683, 0.36019, 0.41893, 0.47951, 0.54223, 0.60423, 0.66913, 0.73422, 0.79841, 0.86557, 0.93481, 1.00439, 1.07524, 1.14637, 1.21774, 1.29063, 1.36293, 1.43752, 1.51231, 1.58643, 1.66249, 1.73902, 1.81352, 1.89175, 1.97101, 2.04411, 2.11809, 2.19456, 2.26601, 2.33191, 2.40488, 2.48191, 2.55629, 2.60234, 2.6784, 2.75378, 2.82641];
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, color) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (color ? ' style="fill:' + ink(color) + '"' : "") + ">" + s + "</text>"; }
  function disc(x, y, r, color, k, s) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" style="fill:' + ink(color) + ";fill-opacity:" + k + ";stroke:" + ink(color) + ';stroke-width:1.8"/>' + (s ? text("lab", x, y + 5, s) : ""); }
  function X(nm) { return X0 + (X1 - X0) * (nm - 340) / 470; }
  function Y(p) { return FOOT - (FOOT - TOP) * p / 100; }
  function share(nm) { return SUM[Math.round((nm - 350) / 10)] / 2 * 237.13 / 1000 * 100; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = share(v.nm) * v.works / 100, e = 1239.842 / v.nm;
      return { energy: e, share: s, grams: s * 1000 * 3600 / 237130 * 2.016, say: v.nm <= 400 ? "violet" : e >= 2.4 ? "good" : e >= 1.6 ? "tight" : "short" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", d = "", nm, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', x = X(v.nm), y = Y(m.share);
      for (nm = 350; nm <= 800; nm += 10) d += (nm === 350 ? "M" : "L") + X(nm).toFixed(1) + " " + Y(share(nm)).toFixed(1);
      out += '<path d="M' + X0 + " " + TOP + "V" + FOOT + "H" + X1 + '" class="axis" style="fill:none"/>';
      [0, 50, 100].forEach(function (g) { out += '<line class="axis" x1="' + (X0 - 5) + '" x2="' + X0 + '" y1="' + Y(g) + '" y2="' + Y(g) + '"/>' + text("num", X0 - 8, Y(g) + 4, String(g), "end"); });
      [400, 500, 600, 700, 800].forEach(function (g) { out += '<line class="axis" x1="' + X(g).toFixed(1) + '" x2="' + X(g).toFixed(1) + '" y1="' + FOOT + '" y2="' + (FOOT + 5) + '"/>' + text("num", X(g), FOOT + 18, String(g)); });
      out += '<path d="' + d + '" style="fill:none;stroke:var(--ink, #1a1a1a);stroke-width:1.6;stroke-dasharray:2 3"/>';
      out += '<line x1="' + x.toFixed(1) + '" x2="' + x.toFixed(1) + '" y1="' + FOOT + '" y2="' + TOP + '" style="stroke:var(--ink, #1a1a1a);stroke-width:0.8;opacity:0.5"/>';
      out += '<rect x="' + (x - 13).toFixed(1) + '" y="' + Y(v.works).toFixed(1) + '" width="12" height="' + (FOOT - Y(v.works)).toFixed(1) + '" style="fill:' + ink(BLUE) + ";fill-opacity:0.3;stroke:" + ink(BLUE) + '"/>';
      out += '<rect x="' + (x + 1).toFixed(1) + '" y="' + y.toFixed(1) + '" width="12" height="' + (FOOT - y).toFixed(1) + '" style="fill:' + ink(GREEN) + ";fill-opacity:0.6;stroke:" + ink(GREEN) + '"/>';
      out += text("lab", X0, 20, vi ? "ph\u1ea7n tr\u0103m c\u1ee7a photon" : "percent of its photons", "start", BLUE) + text("lab", X1, 20, vi ? "ph\u1ea7n tr\u0103m n\u0103ng l\u01b0\u1ee3ng c\u1ee7a n\u1eafng" : "percent of the energy of sunlight", "end", GREEN);
      return out + text("lab", (X0 + X1) / 2, 280, vi ? "b\u01b0\u1edbc s\u00f3ng d\u00e0i nh\u1ea5t m\u00e0 b\u1ed9t nh\u1eadn, nm" : "longest wavelength that the powder takes, nm");
    }
  };
})());

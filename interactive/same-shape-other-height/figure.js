/* P9, chapter 5: one measured curve on any scale; see figure.yaml. */
chbFigure("same-shape-other-height", (function () {
  var W = 460, H = 270, LIGHT = "#0F766E", GRAY = "#6B7280", WRONG = "#BE123C", X0 = 48, X1 = 448, Y0 = 222, Y1 = 24, LOW = 0.03, HIGH = 2;
  var DATA = [[302, 2.8919], [305.5, 2.3703], [308, 1.7729], [310.5, 1.2335], [312.5, 0.748], [315, 0.6879], [317.5, 0.4892], [320, 0.2985], [322.5, 0.2552], [325, 0.211], [327.5, 0.1334]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(x0, y0, x1, y1, hex, wide, dash) { return '<line x1="' + x0.toFixed(1) + '" y1="' + y0.toFixed(1) + '" x2="' + x1.toFixed(1) + '" y2="' + y1.toFixed(1) + '" stroke-width="' + wide + '" ' + ink("stroke", hex) + (dash ? ' stroke-dasharray="6 5"' : "") + "/>"; }
  function px(nm) { return X0 + (nm - 300) / 30 * (X1 - X0); }
  function py(v) { return Y0 - Math.log(v / LOW) / Math.log(HIGH / LOW) * (Y0 - Y1); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = DATA.filter(function (p) { return p[1] * v.s > 1; }).length;
      return { top: DATA[0][1] * v.s, ratio: DATA[0][1] / DATA[7][1], above: n, say: n === 0 ? "none" : n === 1 ? "one" : "more" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function num(y) { return vi ? String(y).replace(".", ",") : String(y); }
      out += '<rect x="' + X0 + '" y="' + Y1 + '" width="' + (X1 - X0) + '" height="' + (py(1) - Y1).toFixed(1) + '" fill-opacity="0.1" ' + ink("fill", WRONG) + "/>";
      [0.05, 0.1, 0.2, 0.5, 1, 2].forEach(function (y) { out += line(X0, py(y), X1, py(y), y === 1 ? WRONG : GRAY, y === 1 ? 1.8 : 0.4, y === 1) + text(X0 - 6, py(y) + 4, num(y), "end"); });
      [300, 305, 310, 315, 320, 325, 330].forEach(function (x) { out += line(px(x), Y0, px(x), Y0 + 5, GRAY, 1) + text(px(x), Y0 + 19, String(x)); });
      out += line(X0, Y0, X1, Y0, GRAY, 1.2) + line(X0, Y0, X0, Y1, GRAY, 1.2);
      out += '<polyline points="' + DATA.map(function (p) { return px(p[0]).toFixed(1) + "," + py(p[1] * v.s).toFixed(1); }).join(" ") + '" fill="none" stroke-width="2" ' + ink("stroke", LIGHT) + "/>";
      DATA.forEach(function (p) {
        var bad = p[1] * v.s > 1;
        out += '<circle cx="' + px(p[0]).toFixed(1) + '" cy="' + py(p[1] * v.s).toFixed(1) + '" r="5" ' + ink("fill", bad ? WRONG : LIGHT) + "/>";
      });
      out += text(X0, 14, vi ? "số gốc axetyl nguyên vẹn trên mỗi photon" : "whole acetyl radicals for each photon", "start");
      out += text((X0 + X1) / 2, H - 8, vi ? "bước sóng, nm" : "wavelength in nm");
      return out;
    },
  };
})());

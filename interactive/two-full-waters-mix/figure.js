/* E4, chapter 11: two waters that are both full of calcite, one with 0.0030 bar of carbon dioxide and one with 0.10 bar, are mixed. The mixture
   lies under the curve and dissolves more. 25 degrees, concentrations for activities. The still twin is in figs/E4/e4-11-calcite.py. */
chbFigure("two-full-waters-mix", (function () {
  var W = 430, H = 270, X0 = 46, X1 = 418, Y0 = 226, Y1 = 26;
  var BG = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, hex, width, dash) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + width + '" ' + (dash ? 'stroke-dasharray="' + dash + '" ' : "") + ink("stroke", hex) + "/>";
  }
  function dot(x, y, r, hex) { return '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + r + '" ' + ink("fill", hex) + "/>"; }
  function path(f, n, hex) {
    var d = [], i, p;
    for (i = 0; i <= n; i += 1) { p = f(i / n); d.push((i ? "L" : "M") + f1(p[0]) + "," + f1(p[1])); }
    return '<path fill="none" stroke-width="2.4" d="' + d.join(" ") + '" ' + ink("stroke", hex) + "/>";
  }
  var CUBE = Math.pow(10, -8.48 - 6.35 + 10.33), KH = Math.pow(10, -1.47), GRAM = 100.087;
  var XA = 1000 * KH * 0.0030, XB = 1000 * KH * 0.10, YA = full(XA), YB = full(XB);
  function full(x) { return 1000 * Math.cbrt(CUBE * x / 4000); }
  function px(x) { return X0 + (X1 - X0) * x / 4; }
  function py(y) { return Y0 + (Y1 - Y0) * y / 3.5; }
  function meal(x, y) {
    var lo = 0, hi = x, d, i;
    for (i = 0; i < 60; i += 1) { d = (lo + hi) / 2; if (full(x - d) > y + d) lo = d; else hi = d; }
    return lo;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = XA * (1 - v.s) + XB * v.s, y = YA * (1 - v.s) + YB * v.s, end = v.s < 0.05 || v.s > 0.95;
      return { x: x, y: y, has: GRAM * y, could: GRAM * full(x), si: end ? 0 : 3 * Math.log10(y / full(x)), d: end ? 0 : GRAM * meal(x, y),
        say: v.s < 0.05 ? "first" : v.s > 0.95 ? "second" : v.s < 0.25 ? "little" : v.s < 0.65 ? "half" : "much" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [BG], d = m.d / GRAM;
      [0, 1, 2, 3].forEach(function (k) {
        out.push(line(X0, py(k), X1, py(k), k ? "#9CA3AF" : "#1a1a1a", k ? 0.5 : 1), text("num", X0 - 6, py(k) + 4, String(k), "end"));
      });
      out.push(line(X0, Y0, X0, Y1 - 6, "#1a1a1a", 1));
      [0, 1, 2, 3, 4].forEach(function (k) { out.push(line(px(k), Y0, px(k), Y0 + 4, "#1a1a1a", 1), text("num", px(k), Y0 + 17, String(k))); });
      out.push(text("lab", X0 + 4, 13, "calcium, mmol/L", "start"), text("lab", px(2), Y0 + 34, vi ? "carbon dioxide tự do trong nước, mmol/L" : "free carbon dioxide in the water, mmol/L"));
      out.push(path(function (u) { var x = 4 * u * u * u; return [px(x), py(full(x))]; }, 90, "#A16207"));
      out.push(line(px(XA), py(YA), px(XB), py(YB), "#6B7280", 1.4, "5 4"), dot(px(XA), py(YA), 4, "#6B7280"), dot(px(XB), py(YB), 4, "#6B7280"));
      out.push(text("lab", px(XA) + 8, py(YA) + 17, "A", "start"), text("lab", px(XB) + 6, py(YB) + 18, "B", "start"));
      out.push(text("lab", px(2.35), py(3.05), vi ? "bão hoà calcite" : "full of calcite", "end", "#A16207"));
      if (d > 0) out.push(line(px(m.x), py(m.y), px(m.x - d), py(m.y + d), "#2B6CB0", 2.4), dot(px(m.x - d), py(m.y + d), 3, "#2B6CB0"));
      out.push(dot(px(m.x), py(m.y), 5.5, "#2B6CB0"));
      return out.join("");
    },
  };
})());

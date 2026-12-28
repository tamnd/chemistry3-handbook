/* E4, chapter 11: calcium in water that is full of calcite, against the pressure of carbon dioxide (eq:gwt-calcite-with-gas), 25 degrees,
   concentrations for activities. The still twin is in figs/E4/e4-11-calcite.py. */
chbFigure("calcite-against-gas", (function () {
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
  var CUBE = Math.pow(10, -8.48 - 6.35 - 1.47 + 10.33), AIR = 0.00042;
  function mole(p) { return Math.cbrt(CUBE * p / 4); }
  function mg(p) { return 40078 * mole(p); }
  function px(p) { return X0 + (X1 - X0) * p / 0.12; }
  function py(q) { return Y0 + (Y1 - Y0) * q / 140; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { ca: mg(v.P), stone: 100087 * mole(v.P), times: v.P / AIR, say: v.P < 0.002 ? "air" : v.P < 0.04 ? "soil" : "rich" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [BG], x = px(v.P), y = py(m.ca);
      [0, 40, 80, 120].forEach(function (k) {
        out.push(line(X0, py(k), X1, py(k), k ? "#9CA3AF" : "#1a1a1a", k ? 0.5 : 1), text("num", X0 - 6, py(k) + 4, t.num(k, 0), "end"));
      });
      out.push(line(X0, Y0, X0, Y1 - 6, "#1a1a1a", 1));
      [0, 0.03, 0.06, 0.09, 0.12].forEach(function (k) { out.push(line(px(k), Y0, px(k), Y0 + 4, "#1a1a1a", 1), text("num", px(k), Y0 + 17, k ? t.num(k, 2) : "0", k > 0.1 ? "end" : "middle")); });
      out.push(text("lab", X0 + 4, 13, vi ? "calcium, mg/L" : "calcium, mg/L", "start"), text("lab", px(0.06), Y0 + 34, vi ? "áp suất carbon dioxide, bar" : "pressure of carbon dioxide, bar"));
      out.push(path(function (u) { var p = 0.12 * u * u * u; return [px(p), py(mg(p))]; }, 90, "#A16207"));
      out.push(line(x, Y0, x, y, "#EA580C", 1, "2 3"), line(X0, y, x, y, "#A16207", 1, "2 3"), dot(x, y, 5.5, "#A16207"));
      out.push(text("lab", X1 - 4, Y0 - 12, vi ? "nước bão hoà calcite" : "water that is full of calcite", "end", "#A16207"));
      return out.join("");
    },
  };
})());

/* E4, chapter 11: the saturation index of calcite in a water with 80 mg/L of calcium and 244 mg/L of hydrogencarbonate, against its pH
   (eq:gwt-si-short). The still twin is in figs/E4/e4-11-index.py. */
chbFigure("index-against-ph", (function () {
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
  var ZERO = 1.85 - Math.log10(80 / 40080 * 244 / 61020);
  function px(ph) { return X0 + (X1 - X0) * (ph - 6.5) / 2; }
  function py(s) { return Y0 + (Y1 - Y0) * (s + 0.6) / 2.2; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.pH - ZERO;
      return { si: s, times: Math.pow(10, s), say: s < -0.3 ? "hungry" : s > 0.3 ? "over" : "near" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [BG], hex = m.si < 0 ? "#2B6CB0" : "#A16207", x = px(v.pH), y = py(m.si);
      [-0.5, 0, 0.5, 1, 1.5].forEach(function (k) {
        out.push(line(X0, py(k), X1, py(k), k === 0 ? "#1a1a1a" : "#9CA3AF", k === 0 ? 1.2 : 0.5), text("num", X0 - 6, py(k) + 4, t.num(k, 1), "end"));
      });
      out.push(line(X0, Y0, X1, Y0, "#1a1a1a", 1), line(X0, Y0, X0, Y1 - 6, "#1a1a1a", 1));
      [6.5, 7, 7.5, 8, 8.5].forEach(function (k) { out.push(line(px(k), Y0, px(k), Y0 + 4, "#1a1a1a", 1), text("num", px(k), Y0 + 17, t.num(k, 1))); });
      out.push(text("lab", X0 + 4, 13, vi ? "chỉ số bão hoà của calcite" : "saturation index of calcite", "start"), text("lab", px(7.5), Y0 + 34, "pH"));
      out.push(text("lab", X0 + 10, py(1.2), vi ? "chứa quá nhiều" : "holds too much", "start", "#A16207"));
      out.push(text("lab", X1 - 4, py(-0.35), vi ? "calcite có thể tan" : "calcite can dissolve", "end", "#2B6CB0"));
      out.push(line(px(6.5), py(6.5 - ZERO), px(8.5), py(8.5 - ZERO), "#6B7280", 2.2));
      out.push(line(x, Y0, x, y, hex, 1, "2 3"), dot(x, y, 5.5, hex));
      return out.join("");
    },
  };
})());

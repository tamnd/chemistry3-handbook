/* P4, chapter 12: the salt effect on a step between two ions, lg(k/k0) = 1.02 zA zB s with s = sqrt(I)/(1 + sqrt(I)). See figure.yaml. */
chbFigure("add-the-salt", (function () {

  var W = 460, H = 232, L = 64, X1 = 430, B = 190, Y0 = 26;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function s(i) { return Math.sqrt(i) / (1 + Math.sqrt(i)); }
  function charge(z) { return z === 0 ? "0" : (Math.abs(z) === 1 ? "" : Math.abs(z)) + (z > 0 ? "+" : "−"); }
  function hue(z) { return z > 0 ? "#BE123C" : z < 0 ? "#1D4ED8" : "#6B7280"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var z = v.za * v.zb;
      return { product: z, factor: Math.pow(10, 1.02 * z * s(v.salt)), say: z === 0 ? "neutral" : v.salt === 0 ? "pure" : z > 0 ? "same" : "opposite" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", z = m.product, hex = hue(z), pts = [], i, x, most = 1.02 * Math.abs(z) * s(0.1), top = Math.log(most > 1.2 ? 256 : most > 0.6 ? 16 : 4) / Math.LN10;
      function X(q) { return L + (300 - L) * q / 0.1; }
      function Y(lg) { return (Y0 + B) / 2 - (B - Y0) / 2 * lg / top; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [-1, -0.5, 0, 0.5, 1].forEach(function (f) {
        var n = Math.pow(10, f * top);
        out.push(line(f ? "grid" : "axis", L, Y(f * top), 300, Y(f * top)), text("num", L - 6, Y(f * top) + 3.5, t.num(n, n < 0.1 ? 3 : n < 10 ? 2 : 0), "end"));
      });
      [0, 0.02, 0.04, 0.06, 0.08, 0.1].forEach(function (q) { out.push(text("num", X(q), B + 15, t.num(q, 2))); });
      out.push(text("lab", L, 14, "k/k<tspan dy=\"4\" font-size=\"75%\">0</tspan>", "middle"), text("lab", 300, B + 32, vi ? "lực ion, mol/L" : "ionic strength, mol/L", "end"));
      for (i = 0; i <= 80; i++) { x = 0.1 * i * i / 6400; pts.push(t.f2(X(x)) + "," + t.f2(Y(1.02 * z * s(x)))); }
      out.push('<polyline fill="none" stroke-width="2.4" ' + ink("stroke", hex) + ' points="' + pts.join(" ") + '"/>');
      out.push('<circle r="5" ' + ink("fill", hex) + ' cx="' + t.f2(X(v.salt)) + '" cy="' + t.f2(Y(1.02 * z * s(v.salt))) + '"/>');
      [[350, v.za, "A"], [412, v.zb, "B"]].forEach(function (p) {
        out.push('<circle r="21" fill-opacity="0.85" ' + ink("fill", hue(p[1])) + ' cx="' + p[0] + '" cy="84"/>', text("num", p[0], 89, charge(p[1]), "middle", ' style="fill:#fff;font-size:16px"'), text("lab", p[0], 126, p[2]));
      });
      out.push(text("lab", 381, 160, vi ? "tích của điện tích" : "product of the charges"), text("lab", 381, 182, (z > 0 ? "+" : z < 0 ? "−" : "") + Math.abs(z), "middle", ' style="font-size:18px"'));
      return out.join("");
    },
  };
})());

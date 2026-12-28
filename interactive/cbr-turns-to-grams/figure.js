/* T3, chapter 5: grams of palladium for one kilogram of product, against the turns. See figure.yaml. */
chbFigure("cbr-turns-to-grams", (function () {
  var W = 460, H = 340, X0 = 62, X1 = 440, Y0 = 232, Y1 = 40, MASS = "#465B73", GONE = "#8F5B00", PD = 106.42;
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(x, y, s, anchor, hex) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + anchor + '"' + (hex ? ' style="fill:' + ink(hex) + '"' : "") + ">" + s + "</text>"; }
  function px(p) { return X0 + (p - 1) / 4 * (X1 - X0); }
  function py(q) { return Y0 - (q + 3) / 6 * (Y0 - Y1); }
  function grams(p, m) { return 1000 * PD / (m * Math.pow(10, p)); }
  function log(x) { return Math.log(x) / Math.LN10; }
  function short(g) { return g >= 10 ? g.toFixed(0) : g >= 1 ? g.toFixed(1) : g >= 0.1 ? g.toFixed(2) : g >= 0.01 ? g.toFixed(3) : g.toFixed(4); }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = grams(v.power, v.mass);
      return { turns: Math.pow(10, v.power), grams: g, rock: 200 * g, say: g >= 5 ? "spoon" : g >= 0.1 ? "crumb" : "dust" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      var ups = ["0.001", "0.01", "0.1", "1", "10", "100", "1000"], ons = ["10", "100", "1000", "10 000", "100 000"];
      for (k = 0; k < 7; k++) out += '<path class="axis" d="M' + X0 + " " + t.f2(py(k - 3)) + "H" + X1 + '" style="stroke-opacity:.25;fill:none"/>' + text(X0 - 7, Math.round(py(k - 3) + 4), ups[k], "end");
      for (k = 0; k < 5; k++) out += '<path class="axis" d="M' + t.f2(px(k + 1)) + " " + Y0 + 'v5" style="fill:none"/>' + text(Math.round(px(k + 1)), Y0 + 19, ons[k], k === 4 ? "end" : "middle");
      out += text(X0 - 50, 20, vi ? "gam palladi cho 1 kg sản phẩm" : "grams of palladium for 1 kg of product", "start") + text(X1, Y0 + 37, vi ? "số vòng" : "turns", "end");
      out += '<path d="M' + X0 + " " + t.f2(py(log(grams(1, v.mass)))) + "L" + X1 + " " + t.f2(py(log(grams(5, v.mass)))) + '" style="fill:none;stroke:' + ink(MASS) + ';stroke-width:2.2"/>';
      var x = px(v.power), y = py(log(m.grams)), right = v.power > 3.6;
      out += '<path d="M' + t.f2(x) + " " + Y0 + "V" + t.f2(y) + '" style="fill:none;stroke:' + ink(MASS) + ';stroke-width:1;stroke-dasharray:3 3"/><circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="6" style="fill:' + MASS + '"/>';
      out += text(Math.round(x + (right ? 8 : 10)), Math.round(y - (right ? 25 : 10)), short(m.grams) + " g", right ? "end" : "start", MASS);
      out += text(X0 - 50, 296, vi ? "đá phía sau kim loại" : "rock behind the metal", "start", GONE);
      out += '<rect x="' + (X0 - 50) + '" y="304" width="' + t.f2(Math.max(m.rock / 42600 * 420, 1)) + '" height="16" style="fill:' + GONE + ";fill-opacity:.3;stroke:" + ink(GONE) + '"/>';
      return decimals(out + text(X1, 296, m.rock.toFixed(m.rock < 10 ? 1 : 0) + " kg", "end", GONE), t);
    }
  };
})());

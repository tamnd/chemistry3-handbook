/* T3, chapter 3: one sum of formulas and the bar that it splits. See figure.yaml. */
chbFigure("cta-count-the-atoms", (function () {
  var W = 460, H = 190, X = 20, L = 420, MASS = "#465B73", GONE = "#8F5B00";
  var ROWS = [
    ["C₂H₄ + C₂H₄O₂ → ", "C₄H₈O₂", "", 88.106, 0],
    ["2 C₂H₆O → ", "C₄H₈O₂", " + 2 H₂", 88.106, 4.032],
    ["C₂H₄O₂ + C₂H₆O → ", "C₄H₈O₂", " + H₂O", 88.106, 18.015],
    ["C₆H₈O₇ + 3 NaHCO₃ → ", "Na₃C₆H₅O₇", " + 3 CO₂ + 3 H₂O", 258.069, 186.072],
    ["2 NaCl + CaCO₃ → ", "Na₂CO₃", " + CaCl₂", 105.988, 110.978],
    ["CH₄ + 2 H₂O → ", "4 H₂", " + CO₂", 8.064, 44.009],
    ["2 H₂O → ", "2 H₂", " + O₂", 4.032, 31.998]
  ];
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(x, y, s, anchor, hex) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y + '" text-anchor="' + anchor + '"' + (hex ? ' style="fill:' + ink(hex) + '"' : "") + ">" + s + "</text>"; }
  function row(v) { return ROWS[Math.max(1, Math.min(7, Math.round(v.which))) - 1]; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = row(v), all = r[3] + r[4];
      return { into: all, keeps: r[3], leaves: r[4], share: 100 * r[3] / all, say: r[4] === 0 ? "all" : r[3] / all < 0.2 ? "light" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", r = row(v), cut = X + L * m.share / 100, k, s;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += '<text class="lab" x="' + (W / 2) + '" y="34" text-anchor="middle">' + r[0] + '<tspan style="font-weight:700;fill:' + ink(MASS) + '">' + r[1] + '</tspan><tspan style="fill:' + ink(GONE) + '">' + r[2] + "</tspan></text>";
      out += '<rect x="' + X + '" y="70" width="' + t.f2(cut - X) + '" height="46" style="fill:' + MASS + ';fill-opacity:.45;stroke:' + ink(MASS) + '"/>';
      if (m.leaves > 0) {
        out += '<rect x="' + t.f2(cut) + '" y="70" width="' + t.f2(X + L - cut) + '" height="46" style="fill:' + GONE + ';fill-opacity:.25;stroke:' + ink(GONE) + '"/>';
        s = "";
        for (k = cut + 4; k < X + L + 46; k += 8) {
          var x1 = Math.min(k, X + L), y1 = 70 + Math.max(0, k - X - L), x2 = Math.max(cut, k - 46), y2 = 70 + Math.min(46, k - cut);
          s += "M" + t.f2(x1) + " " + t.f2(y1) + "L" + t.f2(x2) + " " + t.f2(y2);
        }
        out += '<path d="' + s + '" style="fill:none;stroke:' + ink(GONE) + ';stroke-width:.8"/>';
      }
      out += text(X, 60, vi ? "tất cả những gì đưa vào" : "all that goes in", "start");
      out += text(X, 138, vi ? "vào sản phẩm" : "in the product", "start", MASS);
      out += text(X + L, 138, m.leaves > 0 ? (vi ? "rời đi" : "leaves") : (vi ? "không có gì rời đi" : "nothing leaves"), "end", GONE);
      return out + text(X, 172, vi ? "chữ đậm: sản phẩm mong muốn" : "bold: the wanted product", "start");
    }
  };
})());

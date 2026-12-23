/* O1, chapter 3: an acid and a base in equal amounts, and the part x of the protons that go over. K = x^2/(1 - x)^2, so x = r/(1 + r) with r = sqrt(K).
   The values are those of PKA in figs/O1/_o1_numbers.py, and the curve is that of figs/O1/o1-03-proton-goes-which-way.py. */
chbFigure("proton-goes-which-way", (function () {
  var W = 420, H = 236, X0 = 44, X1 = 400, Y0 = 134, Y1 = 34;
  // the acid, its base, and the number of the acid
  var ACIDS = [["CCl₃COOH", "CCl₃COO⁻", 0.51], ["CH₂ClCOOH", "CH₂ClCOO⁻", 2.87], ["CH₃COOH", "CH₃COO⁻", 4.76], ["(CO₂ + H₂O)", "HCO₃⁻", 6.35],
    ["O₂NC₆H₄OH", "O₂NC₆H₄O⁻", 7.16], ["NH₄⁺", "NH₃", 9.25], ["C₆H₅OH", "C₆H₅O⁻", 9.99]];

  function part(d) { var r = Math.pow(10, d / 2); return 100 * r / (1 + r); }
  function px(d) { return X0 + (X1 - X0) * (d + 10) / 20; }
  function py(p) { return Y0 + (Y1 - Y0) * p / 100; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = ACIDS[Math.round(v.base) - 1][2] - ACIDS[Math.round(v.acid) - 1][2];
      return { d: d, x: part(d), say: d === 0 ? "same" : d >= 4 ? "all" : d > 0 ? "most" : d > -4 ? "few" : "none" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", old = ACIDS[Math.round(v.acid) - 1], fresh = ACIDS[Math.round(v.base) - 1];
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(x, y, s, anchor, size) {
        out.push('<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" style="font-size:' + size + 'px" text-anchor="' + anchor + '">' + s + "</text>");
      }
      text(W / 2, 16, old[0] + " + " + fresh[1] + " ⇌ " + old[1] + " + " + fresh[0], "middle", 14);
      // The curve, with the point of this pair
      out.push('<rect x="' + X0 + '" y="' + Y1 + '" width="' + (px(0) - X0) + '" height="' + (Y0 - Y1) + '" fill="#F9F0E8"/>');
      out.push('<rect x="' + px(0) + '" y="' + Y1 + '" width="' + (X1 - px(0)) + '" height="' + (Y0 - Y1) + '" fill="#E9F3F0"/>');
      out.push('<path class="axis" fill="none" d="M' + X0 + " " + Y1 + "L" + X0 + " " + Y0 + "L" + X1 + " " + Y0 + '"/>');
      [0, 50, 100].forEach(function (p) { text(X0 - 5, py(p) + 4, p, "end", 11); });
      [-8, -4, 0, 4, 8].forEach(function (d) { text(px(d), Y0 + 13, String(d).replace("-", "−"), "middle", 11); });
      var way = [];
      for (var k = 0; k <= 160; k++) way.push(t.f2(px(-10 + k / 8)) + " " + t.f2(py(part(-10 + k / 8))));
      out.push('<path class="line" fill="none" d="M' + way.join("L") + '"/>');
      out.push('<circle class="fill-a" cx="' + t.f2(px(m.d)) + '" cy="' + t.f2(py(m.x)) + '" r="5"/>');
      text(X0 + 8, Y1 + 14, vi ? "phần proton đi qua, %" : "protons that go over, %", "start", 11);
      text(W / 2, Y0 + 27, vi ? "số của acid mới trừ số của acid cũ" : "number of the new acid minus number of the old one", "middle", 11);
      // What is in the glass at the end: two bars, each one the whole amount of one partner
      [[old[0], old[1], m.x, 178], [fresh[1], fresh[0], m.x, 208]].forEach(function (b) {
        var a = 100, w = 220, go = w * b[2] / 100;
        out.push('<rect x="' + a + '" y="' + b[3] + '" width="' + t.f2(w - go) + '" height="16" fill="#D6DAE1"/>');
        out.push('<rect x="' + t.f2(a + w - go) + '" y="' + b[3] + '" width="' + t.f2(go) + '" height="16" class="fill-a"/>');
        text(a - 6, b[3] + 13, b[0], "end", 12);
        text(a + w + 6, b[3] + 13, b[1], "start", 12);
      });
      return out.join("");
    },
  };
})());

/* F1, chapter 2: one solution on two rulers. The upper ruler counts amounts from 0 to 10^e mol/L, and the reader sets e.
   The lower ruler counts factors of ten from 1e-7 to 1e-1 mol/L. The still picture is figs/F1/f1-02-two-rulers.py. */
chbFigure("two-rulers", (function () {
  var W = 420, H = 190, X0 = 30, LONG = 350, YA = 62, YB = 142;

  function ten(k) { return "10<tspan dy=\"-5\" font-size=\"75%\">" + (k < 0 ? "\u2212" + (-k) : k) + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var amount = 100 * Math.pow(10, -v.ph - v.e);
      return { conc: 1000 * Math.pow(10, -v.ph), amount: amount, factor: 100 * (7 - v.ph) / 6,
        say: amount > 100.000001 ? "beyond" : amount < 1 ? "zero" : amount < 10 ? "near" : "seen" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", i, x, k, j;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>',
        '<text class="lab" x="' + X0 + '" y="20">' + (vi ? "thước đếm lượng" : "the ruler of amounts") + "</text>",
        '<text class="lab" x="' + X0 + '" y="' + (YB - 26) + '">' + (vi ? "thước đếm số lần" : "the ruler of factors") + "</text>",
        '<path class="axis" d="M' + X0 + " " + YA + "H" + (X0 + LONG) + "M" + X0 + " " + YB + "H" + (X0 + LONG) + '"/>'];
      for (i = 0; i <= 10; i++) {
        x = X0 + LONG * i / 10;
        out.push('<path class="axis" d="M' + x + " " + (YA - 5) + "V" + (YA + 5) + '"/>');
      }
      out.push('<text class="num" x="' + X0 + '" y="' + (YA + 21) + '" text-anchor="middle">0</text>',
        '<text class="num" x="' + (X0 + LONG) + '" y="' + (YA + 21) + '" text-anchor="middle">' + ten(v.e) + "</text>");
      for (k = -7; k <= -1; k++) {
        x = X0 + LONG * (k + 7) / 6;
        out.push('<path class="axis" d="M' + t.f2(x) + " " + (YB - 5) + "V" + (YB + 5) + '"/>',
          '<text class="num" x="' + t.f2(x) + '" y="' + (YB + 21) + '" text-anchor="middle">' + ten(k) + "</text>");
        for (j = 2; k < -1 && j < 10; j++) {
          x = X0 + LONG * (k + 7 + Math.log10(j)) / 6;
          out.push('<path class="axis" d="M' + t.f2(x) + " " + (YB - 2.5) + "V" + (YB + 2.5) + '"/>');
        }
      }
      if (m.say === "beyond") {
        out.push('<path class="path" d="M' + (X0 + LONG + 6) + " " + YA + "h22m-7 -6l7 6l-7 6" + '"/>');
      } else {
        out.push('<circle class="dot-a" cx="' + t.f2(X0 + LONG * m.amount / 100) + '" cy="' + YA + '" r="6"/>');
      }
      out.push('<circle class="dot-a" cx="' + t.f2(X0 + LONG * m.factor / 100) + '" cy="' + YB + '" r="6"/>');
      out.push('<text class="lab" x="' + (X0 + LONG) + '" y="' + (YB + 40) + '" text-anchor="end">mol/L</text>');
      return out.join("");
    },
  };
})());

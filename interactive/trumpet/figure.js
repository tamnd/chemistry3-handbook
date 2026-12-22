/* F3, chapter 11: the rule of Horwitz as a trumpet. One slider moves the amount. The colours are those of the chapter, mixed with the
   ink of the page. */
chbFigure("trumpet", (function () {
  var W = 400, H = 214, BOTH = "#5B3E8C", X0 = 52, X1 = 388, Y0 = 178, Y1 = 12;
  var AMOUNT = [[0, "pure", "tinh khiết"], [2, "10 g", "10 g"], [4, "100 mg", "100 mg"], [6, "1 mg", "1 mg"], [8, "10 µg", "10 µg"]];

  function X(p) { return X0 + (X1 - X0) * p / 9; }
  function Y(v) { return Y0 - (Y0 - Y1) * (v + 50) / 100; }
  function rule(p) { return Math.pow(2, 1 + 0.5 * p); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function curve(sign) {
    var out = [], k;
    for (k = 0; k <= 90; k += 1) out.push(X(k / 10).toFixed(1) + "," + Y(sign * rule(k / 10)).toFixed(1));
    return out;
  }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = rule(v.less);
      return { scatter: Math.round(s * 10) / 10, low: Math.round(100 - s), high: Math.round(100 + s), exact: s,
        say: v.less < 3 ? "much" : v.less < 6 ? "little" : "trace" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", up = curve(1), down = curve(-1), x = X(v.less);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<polygon points="' + up.concat(down.slice().reverse()).join(" ") + '" fill-opacity="0.16" style="' + ink("fill", BOTH) + '"/>');
      [up, down].forEach(function (c) {
        out.push('<polyline points="' + c.join(" ") + '" fill="none" stroke-width="2" style="' + ink("stroke", BOTH) + '"/>');
      });
      out.push('<line class="ref" x1="' + X0 + '" y1="' + t.f2(Y(0)) + '" x2="' + X1 + '" y2="' + t.f2(Y(0)) + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + Y1 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      [-40, -20, 0, 20, 40].forEach(function (k) {
        out.push('<line class="tick" x1="' + (X0 - 5) + '" y1="' + t.f2(Y(k)) + '" x2="' + X0 + '" y2="' + t.f2(Y(k)) + '"/>');
        out.push(text("num", X0 - 9, Y(k) + 4, (k > 0 ? "+" : "") + t.num(k, 0) + " %", "end"));
      });
      AMOUNT.forEach(function (a) {
        out.push('<line class="tick" x1="' + t.f2(X(a[0])) + '" y1="' + Y0 + '" x2="' + t.f2(X(a[0])) + '" y2="' + (Y0 + 5) + '"/>');
        out.push(text("num", X(a[0]), Y0 + 18, vi ? a[2] : a[1]));
      });
      out.push(text("lab", (X0 + X1) / 2, Y0 + 33, vi ? "lượng chất trong 1 kg" : "substance in 1 kg"));
      out.push('<line x1="' + t.f2(x) + '" y1="' + t.f2(Y(m.exact)) + '" x2="' + t.f2(x) + '" y2="' + t.f2(Y(-m.exact)) + '" stroke-width="2.4" style="' + ink("stroke", BOTH) + '"/>');
      [1, -1].forEach(function (s) {
        out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(Y(s * m.exact)) + '" r="5" style="' + ink("fill", BOTH) + '"/>');
      });
      return out.join("");
    },
  };
})());

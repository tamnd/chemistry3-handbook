/* A1, chapter 4: the plus and the minus charges of 0.050 mol/L of an acid with some sodium, at a pH that the reader guesses.
   The account closes at one pH, found here by halving for the words only. The still picture is
   figs/A1/a1-04-bars-must-match.py. */
chbFigure("bars-must-match", (function () {
  var W = 420, H = 262, Y0 = 214, Y1 = 30, CT = 0.050, KW = 1e-14;
  var ACIDS = [[3.128, 4.761, 6.396], [2.148, 7.199, 12.35], [3.036, 4.366], [4.757]];

  function mean(pk, ph) {
    var a = 1, sum = 1, z = 0;
    pk.forEach(function (p, i) { a *= Math.pow(10, ph - p); sum += a; z += (i + 1) * a; });
    return z / sum;
  }
  function surplus(pk, na, ph) { return na + Math.pow(10, -ph) - CT * mean(pk, ph) - KW * Math.pow(10, ph); }
  function crossing(pk, na) {
    var lo = -2, hi = 16, mid, k;
    for (k = 0; k < 60; k++) { mid = (lo + hi) / 2; if (surplus(pk, na, mid) > 0) lo = mid; else hi = mid; }
    return (lo + hi) / 2;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var pk = ACIDS[v.acid - 1], na = v.na / 1000, off = v.ph - crossing(pk, na);
      return { plus: 1000 * (na + Math.pow(10, -v.ph)), minus: 1000 * (CT * mean(pk, v.ph) + KW * Math.pow(10, v.ph)), z: mean(pk, v.ph),
        say: Math.abs(off) <= 0.0051 ? "closed" : Math.abs(off) < 0.1 ? "near" : off < 0 ? "raise" : "lower" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, y;
      var top = v.na < 5 ? 20 : v.na < 25 ? 40 : v.na < 60 ? 80 : 200;            // mmol/L at the top of the scale
      function Y(c) { return Y0 - (Y0 - Y1) * Math.min(c, top) / top; }
      function box(x, a, b, fill, rim) {
        if (b > a) out.push('<rect x="' + x + '" y="' + t.f2(Y(b)) + '" width="74" height="' + t.f2(Math.max(0, Y(a) - Y(b))) + '" fill="' + fill + '" stroke="' + rim + '" stroke-width="1.2"/>');
      }
      for (k = 0; k <= 4; k++) {
        y = t.f2(Y(k * top / 4));
        out.push('<line class="grid" x1="58" x2="408" y1="' + y + '" y2="' + y + '"/><text class="num" x="52" y="' + (+y + 4) + '" text-anchor="end">' + k * top / 4 + "</text>");
      }
      out.push('<line class="axis" x1="58" x2="408" y1="' + Y0 + '" y2="' + Y0 + '"/><text class="num" x="4" y="14">mmol/L</text>');
      box(130, 0, v.na, "#C9CDD4", "#6B7280");
      box(130, v.na, m.plus, "#F6B98A", "#B45309");
      box(262, 0, m.minus, "#A9C4F8", "#1D4ED8");
      [[130, m.plus], [262, m.minus]].forEach(function (b) {
        if (b[1] > top) out.push('<path fill="#374151" d="M' + (b[0] + 27) + " " + (Y1 - 4) + "h20l-10 -12z" + '"/>');
      });
      if (v.na > 0 && Y0 - Y(v.na) > 18) out.push('<text x="167" y="' + t.f2((Y0 + Y(v.na)) / 2 + 5) + '" font-size="14" text-anchor="middle" fill="#111827">Na<tspan dy="-5" font-size="75%">+</tspan></text>');
      out.push('<text class="lab" x="167" y="' + (Y0 + 20) + '" text-anchor="middle">+</text><text class="lab" x="299" y="' + (Y0 + 20) + '" text-anchor="middle">\u2212</text>');
      return out.join("");
    },
  };
})());

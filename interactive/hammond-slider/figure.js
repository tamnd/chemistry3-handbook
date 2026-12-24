/* O1, chapter 7: you move the end of a step, and the pass moves with it. See figure.yaml. The corner where the two curves cross is
   rounded as in figs/O1/_o1_07.py (two_curves), and its top stays at the height of the crossing. */
chbFigure("hammond-slider", (function () {
  var W = 420, H = 280, X0 = 40, X1 = 370, ZERO = 134, K = 0.78, LINE = 258, HILL = "#0F6868", WARM = "#BE123C", BLUE = "#1D4ED8", GREY = "#6B7280";

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function place(d, e) { return 0.5 + d / (8 * e); }
  function energy(d, e, x) {
    var a = 4 * e * x * x, b = 4 * e * (1 - x) * (1 - x) + d, m = 0.12 * e, u = (x - place(d, e)) / 0.1;
    return (a + b) / 2 - Math.sqrt((a - b) * (a - b) / 4 + m * m) + m * Math.exp(-u * u);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = place(v.d, v.e);
      return { place: x, high: 4 * v.e * x * x, say: x < 0.4 ? "early" : x > 0.6 ? "late" : "middle" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], p = [], i;
      function X(x) { return X0 + (X1 - X0) * x; }
      function Y(h) { return ZERO - K * h; }
      function ball(x, r, hex, s) {
        return '<circle cx="' + t.f2(x) + '" cy="' + LINE + '" r="' + r + '" style="fill:var(--paper, #fff);stroke-width:1.6;' + ink("stroke", hex) + '"/><text class="lab" text-anchor="middle" x="' + t.f2(x) + '" y="' + (LINE + 4) + '">' + s + "</text>";
      }
      for (i = 0; i <= 120; i++) p.push(t.f2(X(i / 120)) + "," + t.f2(Y(energy(v.d, v.e, i / 120))));
      out.push('<line x1="' + X0 + '" y1="' + ZERO + '" x2="' + (X1 + 24) + '" y2="' + ZERO + '" style="stroke-width:1;stroke-dasharray:4 4;' + ink("stroke", GREY) + '"/>');
      out.push('<polyline points="' + p.join(" ") + '" style="fill:none;stroke-width:2.8;' + ink("stroke", HILL) + '"/>');
      out.push('<line x1="' + (X1 + 14) + '" y1="' + ZERO + '" x2="' + (X1 + 14) + '" y2="' + t.f2(Y(v.d)) + '" style="stroke-width:1.8;' + ink("stroke", BLUE) + '"/>');
      out.push('<text class="lab" text-anchor="end" x="' + (W - 4) + '" y="' + t.f2(v.d >= 0 ? Y(v.d) - 8 : Y(v.d) + 16) + '">' + (v.d > 0 ? "+" : "") + t.num(v.d, 0).replace("-", "−") + "</text>");
      var x = X(m.place), h = X0 + 52 + (X1 - X0 - 104) * m.place;
      out.push('<line x1="' + t.f2(x) + '" y1="' + t.f2(Y(m.high)) + '" x2="' + t.f2(h) + '" y2="' + (LINE - 14) + '" style="stroke-width:1.2;stroke-dasharray:3 3;' + ink("stroke", WARM) + '"/>');
      out.push('<circle class="dot-a" r="5" cx="' + t.f2(x) + '" cy="' + t.f2(Y(m.high)) + '"/>');
      out.push('<text class="lab" text-anchor="middle" x="' + t.f2(x) + '" y="' + t.f2(Y(m.high) - 10) + '">' + (vi ? "đèo" : "pass") + "</text>");
      out.push('<line x1="' + X0 + '" y1="' + LINE + '" x2="' + X1 + '" y2="' + LINE + '" style="stroke-width:2;stroke-dasharray:2 4;' + ink("stroke", GREY) + '"/>');
      out.push(ball(X0, 20, HILL, "CH₃") + ball(h, 11, GREY, "H") + ball(X1, 18, BLUE, "X"));
      return out.join("");
    }
  };
})());

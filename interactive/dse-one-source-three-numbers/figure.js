/* P10, chapter 6: one invented source, and its becquerel, gray and sievert. See figure.yaml. */
chbFigure("dse-one-source-three-numbers", (function () {
  var W = 440, H = 310, X0 = 24, X1 = 416, EV = 1.602176634e-19, YEAR = 365.25 * 86400, STAY = 0.055e6, MASS = 70;      // eV that stay from each decay; kg
  function milligray(a, h) { return 1000 * a * YEAR * (h / 24) * STAY * EV / MASS; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = milligray(v.activity, v.hours);
      return { gray: 1000 * g, sievert: 1000 * g * v.weight, say: v.weight > 1 ? "weight" : v.hours < 24 ? "time" : "same" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], k, p;
      var rows = [
        [vi ? "Bao nhiêu lần phân rã mỗi giây?" : "How often does it decay?", "Bq", v.activity, 2, "#7C2D12", 0],
        [vi ? "Bao nhiêu năng lượng ở lại trong mỗi kilôgam?" : "How much energy stays in each kilogram?", vi ? "µGy mỗi năm" : "µGy in a year", m.gray, -2, "#0F766E", 1],
        [vi ? "Sau khi nhân với trọng số của tia" : "After the weight of the ray", vi ? "µSv mỗi năm" : "µSv in a year", m.sievert, -2, "#7C3AED", 1],
      ];
      function x(value, low) { return X0 + (X1 - X0) * (Math.log(value) / Math.LN10 - low) / 6; }       // six powers of ten in each row, so the same factor is the same length
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = 0; k < 3; k++) {
        var y = 14 + 99 * k, r = rows[k], q = Math.max(X0 + 2, x(r[2], r[3]));
        out.push('<text class="lab" x="' + X0 + '" y="' + (y + 12) + '" text-anchor="start">' + r[0] + "</text>");
        for (p = 0; p <= 6; p++) {
          var u = t.f2(X0 + (X1 - X0) * p / 6), e = p + r[3];
          out.push('<path d="M' + u + " " + (y + 20) + "V" + (y + 58) + '" stroke="#CBD5E1" stroke-width="1"/>');
          if (p < 5) out.push('<text class="num" x="' + u + '" y="' + (y + 72) + '" text-anchor="' + (p ? "middle" : "start") + '">' + (e < 0 ? Math.pow(10, e).toFixed(-e) : Math.pow(10, e).toLocaleString("en-US")) + "</text>");
        }
        out.push('<text class="num" x="' + X1 + '" y="' + (y + 72) + '" text-anchor="end">' + r[1] + "</text>");
        out.push('<path d="M' + X0 + " " + (y + 38) + "H" + t.f2(q) + '" stroke="' + r[4] + '" stroke-width="16"/>');
        out.push('<path d="M' + X0 + " " + (y + 20) + "V" + (y + 58) + '" stroke="#374151" stroke-width="1.6"/>');
      }
      return out.join("");
    },
  };
})());

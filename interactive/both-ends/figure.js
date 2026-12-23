/* F3, chapter 6: a solution is good for 30 days at 25 °C and lasts longer in a refrigerator. Each input moves down and up by its uncertainty.
   The still picture is figs/F3/f3-06-both-ends.py. */
chbFigure("both-ends", (function () {
  var W = 400, H = 250, READ = "#4C7391", MEAN = "#B3471B", ALL = "#5B3E8C", X0 = 118, K = 0.46, FROM = 100, TO = 680;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function lasts(days, energy, temp) { return days * Math.exp(1000 * energy / 8.314 * (1 / (273.15 + temp) - 1 / 298.15)); }
  function px(d) { return X0 + K * (d - FROM); }
  function ends(v) {
    return [[lasts(30, 80 - v.ue, 5), lasts(30, 80 + v.ue, 5)], [lasts(30, 80, 5 + v.ut), lasts(30, 80, 5 - v.ut)], [lasts(30 - v.ud, 80, 5), lasts(30 + v.ud, 80, 5)]];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var best = lasts(30, 80, 5), e = ends(v), lo = 0, hi = 0, big = 0, who = "none";
      e.forEach(function (p, i) {
        lo += (p[0] - best) * (p[0] - best);
        hi += (p[1] - best) * (p[1] - best);
        if (p[1] - p[0] > big + 1e-9) { big = p[1] - p[0]; who = ["energy", "cold", "days"][i]; }
      });
      return { low: best - Math.sqrt(lo), high: best + Math.sqrt(hi), say: who };
    },
    draw: function (v, m, t) {
      var s = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], best = lasts(30, 80, 5);
      var rows = ends(v).concat([[m.low, m.high]]), vi = t.lang === "vi";
      var names = vi ? ["năng lượng", "tủ lạnh", "ở 25 °C", "cả ba"] : ["energy", "refrigerator", "at 25 °C", "all three"];
      [200, 300, 400, 500, 600].forEach(function (d) {
        s.push('<line class="grid" x1="' + px(d) + '" y1="24" x2="' + px(d) + '" y2="204"/>');
        s.push('<text class="num" x="' + px(d) + '" y="222" text-anchor="middle">' + t.num(d, 0) + "</text>");
      });
      rows.forEach(function (p, i) {
        var y = 34 + 42 * i + (i === 3 ? 6 : 0), hex = i === 3 ? ALL : READ, b = Math.min(p[1], TO);
        s.push('<text class="lab" x="' + (X0 - 14) + '" y="' + (y + 17) + '" text-anchor="end">' + names[i] + "</text>");
        s.push('<rect x="' + px(p[0]).toFixed(1) + '" y="' + y + '" width="' + (px(b) - px(p[0])).toFixed(1) + '" height="26" style="' + ink("fill", hex) + ';fill-opacity:0.55"/>');
      });
      s.push('<line x1="' + px(best).toFixed(1) + '" y1="20" x2="' + px(best).toFixed(1) + '" y2="204" stroke-width="2" style="' + ink("stroke", MEAN) + '"/>');
      s.push('<text class="lab" x="' + (X0 + K * 290).toFixed(1) + '" y="242" text-anchor="middle">' + (vi ? "số ngày trong tủ lạnh" : "days in the refrigerator") + "</text>");
      return s.join("");
    },
  };
})());

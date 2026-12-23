/* P3, chapter 7: oxygen between a litre of air and a litre of water. The bars are the amounts, the levels are the chemical
   potentials; see figure.yaml. The colours are those of figs/P3/_p3_07.py, mixed with the ink of the page. */
chbFigure("downhill-to-equal", (function () {
  var W = 420, H = 226, RT = 8.314462618 * 298.15 / 1000, DG = 16.4;
  var ALL = 0.21 * 100000 / (8.314462618 * 298.15), GIBBS = "#0F6868", AIR = "#6B7280", WATER = "#1F6FB8", MATTER = "#B45309";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var air = RT * Math.log((ALL - v.w) * 8.314462618 * 298.15 / 100000), water = DG + RT * Math.log(v.w / 1000), gap = air - water;
      return { air: air, water: water, gap: Math.round(Math.abs(gap) * 10) / 10, say: Math.abs(gap) < 0.02 ? "rest" : gap > 0 ? "into" : "out" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var names = vi ? ["không khí", "nước"] : ["air", "water"];
      out.push(text("lab", 100, 16, vi ? "oxygen trong một lít, mmol" : "oxygen in one litre, mmol"));
      out.push(text("lab", 310, 16, vi ? "thế hóa học, kJ/mol" : "chemical potential, kJ/mol"));
      [[ALL - v.w, 60, AIR, 1], [v.w, 140, WATER, 2]].forEach(function (r, k) {
        var h = 150 * r[0] / 8.6;
        out.push('<rect x="' + (r[1] - 24) + '" y="' + (196 - h).toFixed(1) + '" width="48" height="' + h.toFixed(1) + '" fill-opacity="0.65" ' + ink("fill", r[2]) + "/>");
        out.push(text("num", r[1], 190 - h, t.num(r[0], r[3])), text("lab", r[1], 212, names[k]));
      });
      out.push('<line class="axis" x1="24" y1="196" x2="176" y2="196"/>');
      var ya = 60 - 9 * (m.air + 1), yw = 60 - 9 * (m.water + 1), x;       // 9 units for 1 kJ/mol
      [[ya, 262, m.air], [yw, 366, m.water]].forEach(function (r, k) {
        out.push('<line stroke-width="3" ' + ink("stroke", GIBBS) + ' x1="' + (r[1] - 34) + '" x2="' + (r[1] + 34) + '" y1="' + r[0].toFixed(1) + '" y2="' + r[0].toFixed(1) + '"/>');
        out.push(text("num", r[1], r[0] + 14, t.num(r[2], 1)), text("lab", r[1], 212, names[k]));
      });
      if (m.say === "rest") out.push('<line class="ref" x1="296" x2="332" y1="' + ya.toFixed(1) + '" y2="' + ya.toFixed(1) + '"/>');
      else {
        x = m.say === "into" ? [300, ya, 328, yw] : [328, yw, 300, ya];
        var a = Math.atan2(x[3] - x[1], x[2] - x[0]), q = [];
        [2.6, -2.6].forEach(function (s) { q.push((x[2] - 9 * Math.cos(a + s * 0.17)).toFixed(1) + "," + (x[3] - 9 * Math.sin(a + s * 0.17)).toFixed(1)); });
        out.push('<line stroke-width="2.4" ' + ink("stroke", MATTER) + ' x1="' + x[0] + '" y1="' + x[1].toFixed(1) + '" x2="' + x[2] + '" y2="' + x[3].toFixed(1) + '"/>');
        out.push('<polygon ' + ink("fill", MATTER) + ' points="' + x[2] + "," + x[3].toFixed(1) + " " + q.join(" ") + '"/>');
      }
      return out.join("");
    },
  };
})());

/* I1, chapter 6: a metal ion and an anion with two charges each, and how much less than for magnesium the crystal and the water pay;
   the numbers are in figure.yaml. The still twin is the figure i1-06-size-match. */
chbFigure("match-the-ions", (function () {
  var W = 420, H = 270, R = [74, 104, 118, 135], NAME = ["Mg", "Ca", "Sr", "Ba"], FILL = ["#7FB77E", "#C084CF", "#5B8FD6", "#C2574B"], RED = "#BE123C", BLUE = "#1D4ED8";
  function crystal(r) { return 121380 * 8 / r * (1 - 34.5 / r); }
  function water(r) { return 609157 / (r + 142.5); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = crystal(R[0] + v.anion) - crystal(R[v.metal] + v.anion), w = water(R[0]) - water(R[v.metal]);
      return { crystal: c, water: w, say: v.metal === 0 ? "start" : Math.abs(c - w) < 40 ? "close" : c > w ? "better" : "worse" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k = 0.24, a = k * v.anion, b = k * R[v.metal], x = 112, y = 74;
      function ball(cx, r, fill, name) {
        out += '<circle cx="' + t.f2(cx) + '" cy="' + y + '" r="' + t.f2(r) + '" fill="' + fill + '" stroke="#1F2328" stroke-width="1.4"/><text x="' + t.f2(cx) + '" y="' + (y + 5) +
          '" font-size="14" text-anchor="middle" fill="#1F2328">' + name + "</text>";
      }
      ball(x, a, "#F0DC9A", "2−");
      ball(x + a + b, b, FILL[v.metal], NAME[v.metal]);
      out += '<text class="lab" x="270" y="60">' + (vi ? "khoảng cách" : "distance") + '</text><text class="lab" x="270" y="80">' + t.num(v.anion + R[v.metal], 0) + " pm</text>";
      [[m.crystal, RED, vi ? "tinh thể trả ít hơn" : "the crystal pays less by"], [m.water, BLUE, vi ? "nước trả ít hơn" : "the water pays less by"]].forEach(function (r, i) {
        var h = 166 + 48 * i;
        out += '<text class="lab" x="24" y="' + h + '">' + r[2] + '</text><rect x="24" y="' + (h + 6) + '" width="' + t.f2(0.4 * r[0]) + '" height="18" fill="' + r[1] + '"/><text class="num" x="' +
          t.f2(32 + 0.4 * r[0]) + '" y="' + (h + 20) + '">' + t.num(r[0], 0) + " kJ/mol</text>";
      });
      return out + '<text class="num" x="24" y="262">' + (vi ? "so với magnesium" : "compared with magnesium") + "</text>";
    },
  };
})());

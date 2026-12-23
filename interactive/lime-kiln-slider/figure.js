/* I1, chapter 6: the Gibbs energy of a carbonate over the temperature, for a metal and a pressure of the gas that the reader sets;
   the numbers are in figure.yaml. The still twin is the figure i1-06-where-the-gas-wins. */
chbFigure("lime-kiln-slider", (function () {
  var W = 420, H = 290, HEAT = [100.6, 178.3, 234.6, 269.3], ROOM = [175.0, 160.6, 171.0, 172.1], NAME = ["MgCO₃", "CaCO₃", "SrCO₃", "BaCO₃"], INK = ["#3F7F3E", "#8A3FA0", "#2F62AE", "#A3362B"];
  function gibbs(i, lg, kelvin) { return HEAT[i] - kelvin * (ROOM[i] - 8.314 * Math.LN10 * lg) / 1000; }
  function X(k) { return 56 + (k - 300) * 0.23; }
  function Y(e) { return 140 - e * 0.5; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = gibbs(v.metal, v.lg, v.kelvin);
      return { gibbs: g, balance: 1000 * HEAT[v.metal] / (ROOM[v.metal] - 8.314 * Math.LN10 * v.lg), say: Math.abs(g) < 2 ? "even" : g > 0 ? "stays" : "goes" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i;
      function line(lg, dash, wide) {
        var a = 300, b = 1800, low = (HEAT[v.metal] + 200) * 1000 / (ROOM[v.metal] - 8.314 * Math.LN10 * lg);
        if (low < b) b = low;
        out += '<line x1="' + t.f2(X(a)) + '" y1="' + t.f2(Y(gibbs(v.metal, lg, a))) + '" x2="' + t.f2(X(b)) + '" y2="' + t.f2(Y(gibbs(v.metal, lg, b))) + '" style="stroke:' + (dash ? "#8A94A0" : INK[v.metal]) +
          '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="6 5"' : "") + "/>";
      }
      for (i = -200; i <= 200; i += 100) out += '<line class="grid" x1="56" x2="401" y1="' + Y(i) + '" y2="' + Y(i) + '"/><text class="num" x="50" y="' + (Y(i) + 4) + '" text-anchor="end">' + t.num(i, 0) + "</text>";
      for (i = 600; i <= 1800; i += 300) out += '<text class="num" x="' + t.f2(X(i)) + '" y="258" text-anchor="middle">' + i + "</text>";
      out += '<line x1="56" x2="401" y1="' + Y(0) + '" y2="' + Y(0) + '" stroke="currentColor" stroke-width="1.6"/>';
      if (v.lg !== 0) line(0, true, 1.6);
      line(v.lg, false, 2.8);
      out += '<circle cx="' + t.f2(X(v.kelvin)) + '" cy="' + t.f2(Math.min(244, Y(m.gibbs))) + '" r="6.5" fill="' + (m.gibbs < 0 ? "#F5C518" : "#FFFFFF") + '" stroke="#1F2328" stroke-width="2"/>';
      out += '<text class="lab" x="396" y="34" text-anchor="end">' + NAME[v.metal] + "</text>";
      out += '<text class="num" x="56" y="22">' + "ΔG, kJ/mol" + '</text><text class="num" x="401" y="278" text-anchor="end">' + (vi ? "nhiệt độ, K" : "temperature, K") + "</text>";
      return out + (v.lg !== 0 ? '<text class="num" x="62" y="278">' + (vi ? "nét đứt: 1 bar" : "dashed: 1 bar") + "</text>" : "");
    },
  };
})());

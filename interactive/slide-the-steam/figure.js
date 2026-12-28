/* T4, chapter 9: the share of ethane that can become ethene, against the temperature, with a slider for the pressure and one for the steam. Ideal gases, heat
   capacities that do not change, and ethene and hydrogen as the only products. */
chbFigure("slide-the-steam", (function () {
  var W = 440, H = 300, LEFT = 46, TOP = 38, WIDE = 370, HIGH = 206, GAS = 8.314462618, HEAT = 136940, MESS = 120.64, CP = 19.75, T0 = 298.15;

  function constant(celsius) {
    var t = celsius + 273.15;
    return Math.exp(-(HEAT + CP * (t - T0) - t * (MESS + CP * Math.log(t / T0))) / (GAS * t));
  }
  function share(celsius, bar, steam) {          // (K + P) x^2 + K n x - K (1 + n) = 0
    var k = constant(celsius), a = k + bar, b = k * steam, c = k * (1 + steam);
    return (-b + Math.sqrt(b * b + 4 * a * c)) / (2 * a);
  }
  function across(c) { return LEFT + WIDE * (c - 500) / 500; }
  function up(x) { return TOP + HIGH * (1 - x); }
  function line(kind, a, b, c, d) { return '<line class="' + kind + '" x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '"/>'; }
  function text(kind, x, y, s, side) { return '<text class="' + kind + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = share(v.t, v.p, v.n), dry = share(v.t, v.p, 0);
      return { share: 100 * x, dry: 100 * dry, gain: 100 * (x - dry), say: x < 0.3 ? "cold" : x < 0.7 ? "middle" : "hot" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, base = TOP + HIGH, d;
      for (k = 0; k <= 5; k++) {
        out.push(line("grid", across(500 + 100 * k), TOP, across(500 + 100 * k), base), text("num", across(500 + 100 * k), base + 16, t.num(500 + 100 * k, 0)));
        out.push(line("grid", LEFT, up(k / 5), LEFT + WIDE, up(k / 5)), text("num", LEFT - 6, up(k / 5) + 4, t.num(20 * k, 0), "end"));
      }
      out.push(line("axis", LEFT, TOP, LEFT, base), line("axis", LEFT, base, LEFT + WIDE, base));
      [["ref", 0], ["path", v.n]].forEach(function (c) {
        d = [];
        for (k = 0; k <= 100; k++) { d.push(across(500 + 5 * k).toFixed(1) + " " + up(share(500 + 5 * k, v.p, c[1])).toFixed(1)); }
        out.push('<path class="' + c[0] + '" fill="none" d="M' + d.join("L") + '"/>');
      });
      out.push(line("ref", across(v.t), base, across(v.t), up(m.share / 100)));
      out.push('<circle class="dot" r="4.5" cx="' + across(v.t).toFixed(1) + '" cy="' + up(m.share / 100).toFixed(1) + '"/>');
      out.push(text("lab", 12, 20, vi ? "phần ethane có thể phản ứng, %" : "share of the ethane that can react, %", "start"));
      out.push(text("lab", LEFT + WIDE / 2, base + 38, vi ? "nhiệt độ, °C (nét đứt: không có hơi nước)" : "temperature in °C (dashed: without steam)"));
      return out.join("");
    }
  };
})());

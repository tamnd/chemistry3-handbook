/* P6, chapter 14: a valley with twenty open states and a top that you move; see figure.yaml. */
chbFigure("move-the-top", (function () {
  var W = 440, H = 270, WAY = "#1D4ED8", MANY = "#B45309", GREY = "#6B7280", ENERGY = "#BE123C", FACTOR = "#0F6868";
  var OFTEN = 1.380649e-23 * 298.15 / 6.62607015e-34, LOW = 236, UNIT = 3.6, RAISE = "⁰¹²³⁴⁵⁶⁷⁸⁹";
  function power(p) { return "10" + (p < 0 ? "⁻" : "") + String(Math.abs(p)).split("").map(function (d) { return RAISE[+d]; }).join(""); }
  function at(lg) { return 236 - 12 * (lg + 7); }                                    // the scale from 10^-7 to 10^11
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = OFTEN * v.states / 20 * Math.exp(-v.height);
      return { power: Math.log(k) / Math.LN10, same: v.height - Math.log(v.states / 4), say: k > 1 ? "short" : k > 1e-3 ? "clock" : "long" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d = "", i, x, u, high = UNIT * v.height, top = LOW - high;
      var whole = Math.floor(m.power), front = Math.pow(10, m.power - whole);
      if (front >= 9.95) { front = 1; whole += 1; }
      function text(x, y, s, col, more) { out += '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '"' + (col ? ' style="fill:' + col + '"' : "") + (more || "") + ">" + s + "</text>"; }
      function seg(x1, y1, x2, y2, col, wide, more) { out += '<line x1="' + t.f2(x1) + '" y1="' + t.f2(y1) + '" x2="' + t.f2(x2) + '" y2="' + t.f2(y2) + '" stroke="' + col + '" stroke-width="' + wide + '"' + (more || "") + "/>"; }
      for (i = 0; i <= 60; i++) {
        x = 20 + 4 * i;
        u = (i - 30) / 30 * 3;
        d += (i ? "L" : "M") + x + " " + t.f2(LOW - high / Math.pow((Math.exp(u) + Math.exp(-u)) / 2, 2));
      }
      out += '<path d="' + d + "L260 246L20 246Z" + '" fill="' + GREY + '" fill-opacity="0.14"/>';
      out += '<path d="' + d + '" fill="none" stroke="currentColor" stroke-width="2.4"/>';
      for (i = 0; i < 20; i++) seg(20, LOW - 5 - 2.6 * i, 54, LOW - 5 - 2.6 * i, WAY, 1.1);
      for (i = 0; i < v.states; i++) seg(118, top - 5 - 2.6 * i, 162, top - 5 - 2.6 * i, MANY, 1.4);
      seg(140, top, 140, LOW, ENERGY, 2.4);
      text(20, 262, vi ? "thung lũng: 20 trạng thái" : "valley: 20 states", WAY);
      text(170, top - 8, (vi ? "số trạng thái: " : "states: ") + v.states, MANY);
      seg(250, LOW, 250, top, ENERGY, 2);
      out += '<path d="M250 ' + t.f2(top - 1) + 'L245 ' + t.f2(top + 8) + 'L255 ' + t.f2(top + 8) + 'Z" fill="' + ENERGY + '"/>';
      seg(144, top, 256, top, GREY, 0.8, ' stroke-dasharray="4 3"');
      text(258, (LOW + top) / 2 + 4, v.height + " kT", ENERGY);
      seg(338, at(-7), 338, at(11), "currentColor", 1.6);
      for (i = -6; i <= 9; i += 3) {
        seg(334, at(i), 338, at(i), "currentColor", 1.4);
        text(331, at(i) + 4, i === 0 ? "1" : power(i), null, ' text-anchor="end"');
      }
      out += '<path d="M341 ' + t.f2(at(m.power)) + "l10 -5v10Z" + '" fill="' + FACTOR + '"/>';
      text(354, at(m.power) + 4, t.num(front, 1) + " × " + power(whole), FACTOR);
      text(432, 262, vi ? "hằng số tốc độ, 1/s" : "rate constant in 1/s", null, ' text-anchor="end"');
      text(20, 20, vi ? "25 °C, đồi tự đặt ra" : "25 °C, invented hill", GREY);
      return out;
    }
  };
})());

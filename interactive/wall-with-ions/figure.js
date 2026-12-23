/* P3, chapter 7: an ion with one positive charge on the two sides of a wall; see figure.yaml. The colours are those of
   figs/P3/_p3_07.py, mixed with the ink of the page. */
chbFigure("wall-with-ions", (function () {
  var W = 420, H = 236, F = 96485.33212, RT = 8.314462618 * 310.15 / 1000, GIBBS = "#0F6868", VOLT = "#374151";
  var MID = 118, PER = 3.9;                                     // the level inside, and units for 1 kJ/mol

  function y(e) { return MID - PER * e; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 70%, var(--ink, #1a1a1a))"'; }
  function text(c, x, py, s, a) { return '<text class="' + c + '" x="' + x + '" y="' + py.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function level(x0, x1, e) { return '<line stroke-width="3.2" ' + ink("stroke", GIBBS) + ' x1="' + x0 + '" x2="' + x1 + '" y1="' + y(e).toFixed(1) + '" y2="' + y(e).toFixed(1) + '"/>'; }
  function arrow(x, a, b, hex) {
    if (Math.abs(a - b) < 0.05) return "";
    var d = b > a ? 1 : -1, q = y(b), h = Math.min(7, PER * Math.abs(a - b));
    return '<line stroke-width="2.2" ' + ink("stroke", hex) + ' x1="' + x + '" x2="' + x + '" y1="' + y(a).toFixed(1) + '" y2="' + (q + d * h * 0.7).toFixed(1) + '"/>' +
      '<polygon ' + ink("fill", hex) + ' points="' + x + "," + q.toFixed(1) + " " + (x - 4) + "," + (q + d * h).toFixed(1) + " " + (x + 4) + "," + (q + d * h).toFixed(1) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var conc = RT * Math.LN10 * v.s + 0, volt = 0 - F * v.mv / 1e6, sum = conc + volt;
      return { conc: conc, volt: volt, sum: sum, say: v.s === 0 && v.mv === 0 ? "plain" : Math.abs(sum) < 0.03 ? "rest" : sum > 0 ? "comes" : "goes" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<rect x="176" y="14" width="12" height="196" fill="#C7B78E" fill-opacity="0.55"/>');
      out.push(text("lab", 100, 226, vi ? "bên trong" : "inside"), text("lab", 290, 226, vi ? "bên ngoài" : "outside"));
      out.push('<line class="ref" x1="60" x2="380" y1="' + y(0) + '" y2="' + y(0) + '"/>');
      out.push(level(50, 160, 0), level(204, 380, m.sum));
      out.push('<line class="ref" x1="232" x2="330" y1="' + y(m.conc).toFixed(1) + '" y2="' + y(m.conc).toFixed(1) + '"/>');
      out.push(arrow(252, 0, m.conc, GIBBS), arrow(312, m.conc, m.sum, VOLT));
      if (Math.abs(m.conc) > 1) out.push(text("num", 244, y(m.conc / 2) + 4, t.num(m.conc, 1), "end"));
      if (Math.abs(m.volt) > 1) out.push(text("num", 320, y((m.conc + m.sum) / 2) + 4, t.num(m.volt, 1), "start"));
      out.push(text("lab", 100, 24, vi ? "nồng độ" : "concentration", "end"), '<line stroke-width="2.6" ' + ink("stroke", GIBBS) + ' x1="106" x2="126" y1="20" y2="20"/>');
      out.push(text("lab", 100, 40, vi ? "điện áp" : "voltage", "end"), '<line stroke-width="2.6" ' + ink("stroke", VOLT) + ' x1="106" x2="126" y1="36" y2="36"/>');
      return out.join("");
    },
  };
})());

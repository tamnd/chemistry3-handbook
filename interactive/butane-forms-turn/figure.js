/* O3, chapter 3: the back end of butane turns, and its energy goes along the measured curve; see figure.yaml. */
chbFigure("butane-forms-turn", (function () {
  var W = 440, H = 220, RAD = Math.PI / 180, BLUE = "#1D4ED8", ORANGE = "#B45309", INK = "#6B7280";
  var TERMS = [242, 43, 1146, 40, -6, -36], PER = 0.01196266, RT = 8.314462618e-3 * 298;

  // an end of the molecule seen along the middle bond: bonds from the rim (back) or from the middle (front)
  function ends(cx, cy, r, reach, turn, front, back, text, t) {
    var out = [];
    function spoke(a, from, name, colour, wide) {
      var x = Math.sin(a * RAD), y = -Math.cos(a * RAD);
      out.push('<line x1="' + t.f2(cx + from * x) + '" y1="' + t.f2(cy + from * y) + '" x2="' + t.f2(cx + reach * x) + '" y2="' + t.f2(cy + reach * y) +
        '" stroke="' + colour + '" stroke-width="' + wide + '"/>');
      return function (far) { text("lab", cx + far * x, cy + far * y + 4, name, "middle", colour); };
    }
    var names = back.map(function (b, i) { return spoke(turn + 120 * i, r, b[0], b[1], b[2]); });
    out.push('<circle class="body" cx="' + cx + '" cy="' + cy + '" r="' + r + '"/>');
    var first = front.map(function (b, i) { return spoke(120 * i, 0, b[0], b[1], b[2]); });
    return { svg: out.join(""), letters: function () { first.forEach(function (f) { f(reach + 11); }); names.forEach(function (f) { f(reach + 27); }); } };
  }

  function energy(angle) {
    return PER * TERMS.reduce(function (s, k, i) { return s + k / 2 * (1 - Math.cos((i + 1) * (180 - angle) * RAD)); }, 0);
  }
  function X(a) { return 206 + 212 * a / 360; }
  function Y(e) { return 178 - 7.6 * e; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = energy(v.angle), off = Math.abs(v.angle - 180);
      return { energy: e, hundred: 100 * Math.exp(-e / RT), say: off <= 14 ? "anti" : Math.abs(off - 118) <= 14 ? "gauche" : off >= 166 || Math.abs(off - 60) <= 14 ? "top" : "between" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], late = [], d = [], a;
      function text(cls, x, y, s, anchor, colour) {
        late.push('<text class="' + cls + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + anchor + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>");
      }
      var e = ends(86, 104, 21, 46, v.angle, [["CH\u2083", ORANGE, 3.4], ["H", INK, 1.5], ["H", INK, 1.5]], [["CH\u2083", ORANGE, 3.4], ["H", INK, 1.5], ["H", INK, 1.5]], text, t);
      out.push(e.svg);
      e.letters();
      out.push('<line class="axis" x1="' + X(0) + '" x2="' + X(0) + '" y1="36" y2="178"/><line class="axis" x1="' + X(0) + '" x2="' + X(360) + '" y1="178" y2="178"/>');
      [0, 5, 10, 15].forEach(function (s) { text("num", X(0) - 5, Y(s) + 3.5, String(s), "end"); });
      [0, 60, 120, 180, 240, 300, 360].forEach(function (s) { text("num", X(s), 192, String(s), "middle"); });
      text("num", X(180), 210, vi ? "góc giữa hai nhóm methyl, độ" : "angle between the methyl groups, degrees", "middle");
      text("num", X(0) - 18, 22, vi ? "năng lượng, kJ/mol" : "energy, kJ/mol", "start");
      for (a = 0; a <= 360; a += 3) d.push((a ? "L" : "M") + t.f2(X(a)) + " " + t.f2(Y(energy(a))));
      out.push('<path d="' + d.join(" ") + '" fill="none" stroke="' + BLUE + '" stroke-width="2"/>');
      out.push('<circle cx="' + t.f2(X(v.angle)) + '" cy="' + t.f2(Y(m.energy)) + '" r="5" fill="' + ORANGE + '"/>');
      return out.join("") + late.join("");
    },
  };
})());

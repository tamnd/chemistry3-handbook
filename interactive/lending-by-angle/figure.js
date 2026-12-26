/* O3, chapter 3: how much a full bond overlaps with an empty partner, against the angle; see figure.yaml. */
chbFigure("lending-by-angle", (function () {
  var W = 440, H = 220, RAD = Math.PI / 180, BLUE = "#1D4ED8", ORANGE = "#B45309", INK = "#6B7280";
  // from 0 to 180 degrees in steps of 5
  var LIST = [0.02602, 0.02588, 0.02549, 0.02482, 0.02387, 0.02264, 0.02111, 0.01926, 0.01711, 0.01463, 0.01183, 0.00871, 0.00528, 0.00156, -0.00243, -0.00667, -0.01113, -0.01577, -0.02054, -0.02542, -0.03034, -0.03528, -0.04016, -0.04496, -0.04963, -0.05411, -0.05836, -0.06234, -0.06602, -0.06935, -0.07231, -0.07486, -0.07698, -0.07865, -0.07986, -0.08059, -0.08083];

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

  function X(a) { return 212 + 200 * a / 180; }
  function Y(s) { return 78 - 1150 * s; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = LIST[Math.round(v.angle / 5)], part = 100 * Math.pow(s / LIST[36], 2);
      return { overlap: s, square: part, say: v.angle >= 165 ? "anti" : Math.abs(s) < 0.006 ? "zero" : v.angle < 90 ? "small" : "large" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], late = [];
      function text(cls, x, y, s, anchor, colour) {
        late.push('<text class="' + cls + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + anchor + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>");
      }
      var e = ends(82, 98, 21, 46, v.angle, [["H", BLUE, 3.4], ["H", INK, 1.5], ["H", INK, 1.5]], [["H", ORANGE, 3.4], ["H", INK, 1.5], ["H", INK, 1.5]], text, t);
      out.push(e.svg);
      e.letters();
      text("num", 82, 198, vi ? "liên kết đầy (trước)" : "full bond (front)", "middle", BLUE);
      text("num", 82, 212, vi ? "orbital trống (sau)" : "empty partner (back)", "middle", ORANGE);
      out.push('<line class="axis" x1="' + X(0) + '" x2="' + X(0) + '" y1="36" y2="178"/><line class="axis" x1="' + X(0) + '" x2="' + X(180) + '" y1="178" y2="178"/>');
      out.push('<line class="ref" x1="' + X(0) + '" x2="' + X(180) + '" y1="' + Y(0) + '" y2="' + Y(0) + '"/>');
      [0.02, 0, -0.04, -0.08].forEach(function (s) { text("num", X(0) - 5, Y(s) + 3.5, s === 0 ? "0" : (s < 0 ? "\u2212" : "") + t.num(Math.abs(s), 2), "end"); });
      [0, 60, 120, 180].forEach(function (a) { text("num", X(a), 192, String(a), "middle"); });
      text("num", X(90), 210, vi ? "góc giữa hai liên kết, độ" : "angle between the two bonds, degrees", "middle");
      text("num", X(0) - 26, 22, vi ? "độ xen phủ" : "overlap", "start");
      out.push('<path d="' + LIST.map(function (s, i) { return (i ? "L" : "M") + t.f2(X(5 * i)) + " " + t.f2(Y(s)); }).join(" ") + '" fill="none" stroke="' + ORANGE + '" stroke-width="2"/>');
      out.push('<line x1="' + t.f2(X(v.angle)) + '" x2="' + t.f2(X(v.angle)) + '" y1="' + t.f2(Y(0)) + '" y2="' + t.f2(Y(m.overlap)) + '" stroke="' + ORANGE + '" stroke-width="1.2"/>');
      out.push('<circle cx="' + t.f2(X(v.angle)) + '" cy="' + t.f2(Y(m.overlap)) + '" r="5" fill="' + ORANGE + '"/>');
      return out.join("") + late.join("");
    },
  };
})());

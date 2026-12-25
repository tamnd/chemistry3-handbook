/* O2, chapter 13: the dial of glucose in water at 20 °C for any mixture of the two forms at the start. The end and the constant are those of the text, from the
   readings of Isbell and Pigman (1937). The still twin is figs/O2/o2-13-turning-of-glucose.py. */
chbFigure("turning-of-glucose", (function () {
  var W = 460, H = 232, LOW = 18.7, HIGH = 112.2, LAST = 34.0 / 93.5, RATE = 0.0146, BROWN = "#B45309", BLUE = "#1D4ED8";
  var X0 = 262, Y0 = 188, SX = 175 / 360, SY = 150 / 120;
  function share(v, time) { return LAST + (v.start / 100 - LAST) * Math.exp(-RATE * time); }
  function dial(x) { return LOW + (HIGH - LOW) * x; }
  function ink(colour) { return "color-mix(in srgb, " + colour + " 80%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = share(v, v.time), d = dial(x), end = dial(LAST);
      return { dial: d, alpha: 100 * x, beta: 100 * (1 - x), say: Math.abs(dial(v.start / 100) - end) < 0.5 ? "still" : Math.abs(d - end) < 0.5 ? "end" : d > end ? "falls" : "climbs" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d = "";
      function text(x, y, words, anchor, size, colour) {
        out.push('<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + anchor + '" style="font-size:' + size + "px" + (colour ? ";fill:" + ink(colour) : "") + '">' + words + "</text>");
      }
      function on(angle, r) { var a = angle * Math.PI / 180; return [78 + r * Math.sin(a), 92 - r * Math.cos(a)]; }
      out.push('<circle class="box" cx="78" cy="92" r="56"/>');
      for (k = 0; k <= 120; k += 20) {
        var p = on(k, 56), q = on(k, 50), w = on(k, 67);
        out.push('<line class="tick" x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0]) + '" y2="' + t.f2(q[1]) + '"/>');
        text(t.f2(w[0]), t.f2(w[1] + 4), k, "middle", 11);
      }
      var tip = on(m.dial, 46);
      out.push('<line class="force" x1="78" y1="92" x2="' + t.f2(tip[0]) + '" y2="' + t.f2(tip[1]) + '" stroke-width="3"/><circle class="fill-a" cx="78" cy="92" r="4"/>');
      text(78, 172, vi ? "mặt chia độ" : "the dial", "middle", 12);
      [["α", m.alpha, BROWN, 172], ["β", m.beta, BLUE, 208]].forEach(function (b) {
        var h = 1.2 * b[1];
        out.push('<rect class="box" x="' + (b[3] - 12) + '" y="32" width="24" height="120"/>');
        out.push('<rect x="' + (b[3] - 12) + '" y="' + t.f2(152 - h) + '" width="24" height="' + t.f2(h) + '" fill="' + b[2] + '" fill-opacity="0.75"/>');
        text(b[3], 26, b[0], "middle", 14, b[2]);
        text(b[3], 167, Math.round(b[1]) + " %", "middle", 11);
      });
      out.push('<path class="axis" d="M' + X0 + " " + (Y0 - 120 * SY - 6) + "L" + X0 + " " + Y0 + "L" + (X0 + 360 * SX + 6) + " " + Y0 + '"/>');
      for (k = 0; k <= 120; k += 40) text(X0 - 6, t.f2(Y0 - SY * k + 4), k, "end", 11);
      for (k = 0; k <= 360; k += 120) text(t.f2(X0 + SX * k), Y0 + 15, k, "middle", 11);
      text(X0 + 360 * SX, Y0 + 31, vi ? "phút" : "minutes", "end", 12);
      var y = t.f2(Y0 - SY * dial(LAST));
      out.push('<line class="ref" x1="' + X0 + '" y1="' + y + '" x2="' + (X0 + 360 * SX) + '" y2="' + y + '"/>');
      for (k = 0; k <= 360; k += 5) d += (k ? "L" : "M") + t.f2(X0 + SX * k) + " " + t.f2(Y0 - SY * dial(share(v, k)));
      out.push('<path class="path" d="' + d + '"/><circle class="fill-a" cx="' + t.f2(X0 + SX * v.time) + '" cy="' + t.f2(Y0 - SY * m.dial) + '" r="5"/>');
      return out.join("");
    },
  };
})());

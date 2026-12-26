/* O3, chapter 6: one tilt on a hill and on a valley. See figure.yaml. */
chbFigure("parabola-slider", (function () {
  var W = 420, H = 250, UNIT = 38, HILL = "#1D4ED8", VALLEY = "#B45309", GREY = "#6B7280";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var top = -v.s / (2 * v.a), bottom = v.s / (2 * v.b);
      return { top: top === 0 ? 0 : top, bottom: bottom === 0 ? 0 : bottom, say: Math.abs(v.s) < 0.001 ? "level" : "opposite" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(x, y, words) { return '<text class="lab" text-anchor="middle" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + words + "</text>"; }
      function side(cx, zero, f, place, hex, title, foot) {
        function Y(h) { return zero - UNIT * h; }
        function line(g, style) {                                     // only the part that stays between the title and the foot
          var p = [], x;
          for (x = -2.45; x <= 2.451; x += 0.05) if (Y(g(x)) > 28 && Y(g(x)) < 196) p.push(t.f2(cx + UNIT * x) + "," + t.f2(Y(g(x))));
          return '<polyline points="' + p.join(" ") + '" style="fill:none;' + style + '"/>';
        }
        var x = cx + UNIT * place, y = Y(f(place, v.s));
        out.push(line(function (q) { return f(q, 0); }, "stroke-width:1.4;stroke-dasharray:5 4;" + ink("stroke", GREY)));
        out.push(line(function (q) { return f(q, v.s); }, "stroke-width:2.8;" + ink("stroke", hex)));
        out.push('<line x1="' + cx + '" y1="' + zero + '" x2="' + cx + '" y2="212" style="stroke-width:1;stroke-dasharray:2 3;' + ink("stroke", GREY) + '"/>');
        out.push('<line x1="' + t.f2(x) + '" y1="' + t.f2(y) + '" x2="' + t.f2(x) + '" y2="212" style="stroke-width:1;stroke-dasharray:2 3;' + ink("stroke", hex) + '"/>');
        out.push('<line x1="' + cx + '" y1="212" x2="' + t.f2(x) + '" y2="212" style="stroke-width:3;' + ink("stroke", hex) + '"/>');
        out.push('<circle r="4" cx="' + cx + '" cy="' + zero + '" style="fill:var(--paper, #fff);stroke-width:1.4;' + ink("stroke", GREY) + '"/>');
        out.push('<circle r="5" cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" style="' + ink("fill", hex) + '"/>');
        out.push(text(cx, 18, title), text(cx, 236, foot));
      }
      side(106, 118, function (x, s) { return -v.a * x * x - s * x; }, m.top, HILL, vi ? "dọc theo đường: đồi" : "along the road: a hill", vi ? "đỉnh đồi dời đi" : "way of the top");
      side(314, 108, function (x, s) { return v.b * x * x - s * x; }, m.bottom, VALLEY, vi ? "ngang đường: thung lũng" : "across the road: a valley", vi ? "đáy thung lũng dời đi" : "way of the floor");
      return out.join("");
    }
  };
})());

/* M3, chapter 3: a scan over a surface beside a shadow through a thin piece, step by step. The shades of the scan are ours: 9 is a rim. See figure.yaml. */
chbFigure("scan-or-shine-through", (function () {
  var W = 480, H = 330, BLUE = "#1D4ED8", CLAY = "#B45309", VIOLET = "#7C3AED", EDGE = "#334155";
  var ROWS = ["55999993339", "55955593335", "55995559395", "59499999339", "94444449333", "94449449333", "94449449339", "55999999229", "55595559222", "55595559222", "99995599922"];
  function grey(v) { var k = Math.round(255 * v); return "rgb(" + k + "," + k + "," + k + ")"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { left: 11 * v.step, right: v.step ? 121 : 0, say: v.step === 0 ? "nothing" : v.step === 1 ? "first" : v.step < 11 ? "growing" : "done" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, j, s = 13, x0 = 48, y0 = 168, on = v.step > 0;
      function word(x, y, w, side, colour) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + w + "</text>"; }
      function line(a, b, c, d, colour, w) { return '<line x1="' + t.f2(a) + '" y1="' + t.f2(b) + '" x2="' + t.f2(c) + '" y2="' + t.f2(d) + '" style="stroke:' + colour + ";stroke-width:" + w + '"/>'; }
      out.push(word(120, 20, vi ? "quét một bề mặt" : "scan a surface"), word(360, 20, vi ? "chiếu qua một lát mỏng" : "shine through a thin piece"));
      // the surface with its beam: the row of the beam goes from the back to the front
      out.push('<path d="M40 128L160 128L190 92L70 92Z" style="fill:#CBD5E1;stroke:' + EDGE + '"/>');
      if (on) {
        var u = (Math.min(v.step, 11) - 0.5) / 11, y = 92 + 36 * u, x = 70 - 30 * u;
        out.push(line(x, y, x + 120, y, BLUE, 1.4), '<path d="M' + t.f2(x + 74) + " 32L" + t.f2(x + 86) + " 32L" + t.f2(x + 81) + " " + t.f2(y) + "L" + t.f2(x + 79) + " " + t.f2(y) + 'Z" style="fill:' + BLUE + ';fill-opacity:0.6"/>', line(x + 82, y - 1, 194, 62, CLAY, 1.6));
      }
      out.push('<rect x="180" y="42" width="62" height="22" rx="4" style="fill:none;stroke:' + CLAY + '"/>', word(211, 58, vi ? "bộ đếm" : "counter"));
      for (j = 0; j < 11; j += 1) for (i = 0; i < 11; i += 1) if (j < v.step) {
        var k = +ROWS[j][i];
        out.push('<rect x="' + (x0 + s * i) + '" y="' + (y0 + s * j) + '" width="' + (s + 0.4) + '" height="' + (s + 0.4) + '" style="fill:' + grey(k === 9 ? 0.95 : 0.35 + k / 20) + '"/>');
      }
      out.push('<rect x="' + x0 + '" y="' + y0 + '" width="143" height="143" style="fill:none;stroke:' + EDGE + '"/>');
      // the thin piece, the lens and the shadow
      out.push('<rect x="318" y="56" width="84" height="7" style="fill:#94A3B8;stroke:' + EDGE + '"/>', word(410, 64, vi ? "lát mỏng" : "thin piece", "start"));
      if (on) for (i = 0; i < 6; i += 1) {
        x = 330 + 12 * i;
        out.push(line(x, 32, x, 55, BLUE, 1.6), line(x, 64, x, 98, BLUE, 1), line(x, 98, 360, 128, BLUE, 1), line(360, 128, 360 + (360 - x) * 2.1, 166, BLUE, 1));
      }
      out.push('<ellipse cx="360" cy="98" rx="46" ry="7" style="fill:' + VIOLET + ";fill-opacity:0.25;stroke:" + VIOLET + '"/>', word(414, 103, vi ? "thấu kính" : "lens", "start"));
      out.push('<rect x="288.5" y="' + y0 + '" width="143" height="143" style="fill:' + (on ? grey(0.2) : "none") + ";stroke:" + EDGE + '"/>');
      if (on) for (j = -8; j <= 8; j += 1) for (i = -8; i <= 8; i += 1) [12, 47].forEach(function (deg, side) {
        var a = deg * Math.PI / 180, p = 16 * (i + (j & 1 ? 0.5 : 0)), q = 13.9 * j + 2, dx = p * Math.cos(a) - q * Math.sin(a), dy = p * Math.sin(a) + q * Math.cos(a), off = dx - 0.5 * dy;
        if (Math.abs(dx) < 67 && Math.abs(dy) < 67 && (side ? off > 3 : off < -3)) out.push('<circle cx="' + t.f2(360 + dx) + '" cy="' + t.f2(y0 + 71.5 - dy) + '" r="4" style="fill:' + grey(0.25 + 0.65 * Math.min(1, v.step / 11)) + '"/>');
      });
      if (on) out.push('<line x1="324.25" y1="311" x2="395.75" y2="168" style="stroke:' + grey(0.7) + ';stroke-width:1;stroke-dasharray:4 3"/>');
      return out.join("");
    },
  };
})());

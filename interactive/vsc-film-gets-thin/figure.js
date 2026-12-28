/* T2, chapter 2: a film on a sheet of 10 cm that drains. Thickness = root(eta z / (rho g t)), the mean is two thirds of it at the edge. */
chbFigure("vsc-film-gets-thin", (function () {
  var W = 440, H = 300, LEFT = 170, RIGHT = 420, FOOT = 244, TOP = 44, SHEET = 24;
  var ETA = [0.0585, 0.001], RHO = [1286, 998];

  function edge(min, k) { return 1e6 * Math.sqrt(ETA[k] * 0.1 / (RHO[k] * 9.81 * 60 * min)); }
  function px(min) { return LEFT + (RIGHT - LEFT) * min / 10; }
  function py(um) { return FOOT - (FOOT - TOP) * um / 120; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var mean = 2 / 3 * edge(v.minutes, v.liquid);
      return { mean: mean, mass: 2e-5 * mean * RHO[v.liquid], say: v.liquid ? "water" : v.minutes < 1 ? "runs" : v.minutes <= 4 ? "slower" : "stays" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, film = "M" + SHEET + " " + TOP, line = "", min;
      for (i = 1; i <= 40; i++) { film += "L" + t.f2(SHEET + 0.62 * edge(v.minutes, v.liquid) * i / 40) + " " + t.f2(TOP + (FOOT - TOP) * i * i / 1600); }
      out.push('<path class="fill-soft" d="' + film + "L" + SHEET + " " + FOOT + 'Z" stroke="currentColor" stroke-width="1"/>');
      out.push('<line class="axis" x1="' + SHEET + '" y1="' + TOP + '" x2="' + SHEET + '" y2="' + FOOT + '"/>');
      out.push('<text class="lab" x="12" y="24" text-anchor="start">' + (vi ? "tấm nhựa 10 cm" : "sheet of 10 cm") + "</text>");
      for (i = 0; i <= 120; i += 40) {
        out.push('<line class="grid" x1="' + LEFT + '" y1="' + t.f2(py(i)) + '" x2="' + RIGHT + '" y2="' + t.f2(py(i)) + '"/>');
        out.push('<text class="num" x="' + (LEFT - 6) + '" y="' + t.f2(py(i) + 4) + '" text-anchor="end">' + i + "</text>");
      }
      for (i = 0; i <= 10; i += 2) { out.push('<text class="num" x="' + px(i) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + i + "</text>"); }
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + RIGHT + '" y2="' + FOOT + '"/><line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + LEFT + '" y2="' + TOP + '"/>');
      for (i = 0; i <= 80; i++) {
        min = 0.25 * Math.pow(40, i / 80);
        line += (i ? "L" : "M") + t.f2(px(min)) + " " + t.f2(py(2 / 3 * edge(min, v.liquid)));
      }
      out.push('<path class="path" fill="none" d="' + line + '"/>');
      out.push('<line class="ref" x1="' + t.f2(px(v.minutes)) + '" y1="' + FOOT + '" x2="' + t.f2(px(v.minutes)) + '" y2="' + t.f2(py(m.mean)) + '"/>');
      out.push('<circle class="dot" r="6" cx="' + t.f2(px(v.minutes)) + '" cy="' + t.f2(py(m.mean)) + '"/>');
      out.push('<text class="lab" x="' + RIGHT + '" y="24" text-anchor="end">' + (vi ? "màng trung bình, µm" : "mean film in µm") + "</text>");
      out.push('<text class="lab" x="' + ((LEFT + RIGHT) / 2) + '" y="' + (FOOT + 40) + '" text-anchor="middle">' + (vi ? "thời gian, phút" : "time in minutes") + "</text>");
      out.push('<text class="lab" x="12" y="' + (FOOT + 40) + '" text-anchor="start">' + (v.liquid ? (vi ? "nước" : "water") : (vi ? "xi-rô" : "syrup")) + "</text>");
      return out.join("");
    },
  };
})());

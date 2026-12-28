/* A3, chapter 8: ten molecules of each colour, held or afloat, and the places of the two spots. See figure.yaml. */
chbFigure("go-and-stop", (function () {
  var W = 460, H = 262, BLUE = "#1D4ED8", OCHRE = "#A16207", FIBRE = "#8B7355", WATER = "#0E7490", ORDER = [1, 4, 6, 9, 0, 3, 8, 5, 2, 7], ZS = [-16, 8, -6, 17, -19];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function round(x) { return Math.round(x * 1e9) / 1e9; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = round(v.blue * v.front), b = round(v.ochre * v.front), g = round(Math.abs(b - a));
      return { first: a, second: b, gap: g, say: g === 0 ? "same" : g < 6 ? "near" : "apart" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], S = 340, base = 236, mm = 2.6;
      function y(d) { return base - d * mm; }
      [[60, OCHRE, v.ochre], [182, BLUE, v.blue]].forEach(function (g) {
        var up = Math.round(10 * g[2]), k, x, z, on;
        out.push('<rect x="12" width="296" y="' + (g[0] - 36) + '" height="72" fill="' + WATER + '" fill-opacity="0.13"/>');
        [g[0] - 42, g[0] + 34].forEach(function (z0) { out.push('<rect x="12" width="296" y="' + z0 + '" height="8" rx="3" fill="' + FIBRE + '" fill-opacity="0.55"/>'); });
        for (k = 0; k < 10; k++) {
          on = ORDER.indexOf(k) < up; x = 30 + 28.5 * k; z = on ? g[0] + ZS[k % 5] : g[0] + (k % 2 ? -28 : 28);
          out.push('<circle r="6" cx="' + t.f2(x) + '" cy="' + t.f2(z) + '" ' + ink("fill", g[1]) + "/>");
          if (g[1] === OCHRE) out.push('<circle r="2.4" cx="' + t.f2(x) + '" cy="' + t.f2(z) + '" fill="#FFFFFF"/>');
          if (on) out.push('<path fill="none" stroke-width="1.4" ' + ink("stroke", WATER) + ' d="M' + t.f2(x + 8) + " " + t.f2(z) + "h11m-4 -3l4 3l-4 3" + '"/>');
        }
        out.push(text("num", 12, g[0] + 58, (vi ? up + " đang trôi, " + (10 - up) + " bị giữ" : up + " float, " + (10 - up) + " are held"), "start"));
      });
      out.push('<rect x="' + S + '" width="48" y="' + t.f2(y(87)) + '" height="' + t.f2(94 * mm) + '" fill="#FFFFFF" fill-opacity="0.9"/>',
        '<rect x="' + S + '" width="48" y="' + t.f2(y(v.front)) + '" height="' + t.f2((v.front + 7) * mm) + '" fill="' + WATER + '" fill-opacity="0.18"/>',
        '<rect stroke-width="1.2" fill="none" stroke="#6B7280" x="' + S + '" width="48" y="' + t.f2(y(87)) + '" height="' + t.f2(94 * mm) + '"/>');
      [0, v.front].forEach(function (d) { out.push('<line class="axis" x1="' + S + '" x2="' + (S + 48) + '" y1="' + t.f2(y(d)) + '" y2="' + t.f2(y(d)) + '"/>'); });
      out.push('<ellipse rx="13" ry="7.8" cx="' + (S + 24) + '" cy="' + t.f2(y(m.first)) + '" fill-opacity="0.8" ' + ink("fill", BLUE) + "/>");
      out.push('<ellipse rx="9" ry="5" cx="' + (S + 24) + '" cy="' + t.f2(y(m.second)) + '" fill="#FFFFFF" fill-opacity="0.75" stroke-width="5" ' + ink("stroke", OCHRE) + "/>");
      out.push(text("num", S + 54, y(v.front) + 4, vi ? "mép trước" : "front", "start"), text("num", S + 54, y(0) + 4, vi ? "xuất phát" : "start", "start"));
      return out.join("");
    },
  };
})());

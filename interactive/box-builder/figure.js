/* A3, chapter 4: a box seen from above, and the colours on its scale of 130 mm; see figure.yaml. */
chbFigure("box-builder", (function () {
  var W = 460, H = 270, X0 = 40, BASE = 112, K = 0.62, S0 = 35, PAPER = 130, S = 3, STRIPS = 90, BLUE = 450, GREEN = 550, RED = 650;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  /* About the colour of a wavelength in nm, darkened as in the printed figures. */
  function colour(nm) {
    var s = [[380, 0.45, 0, 0.75], [440, 0.2, 0.1, 0.95], [490, 0, 0.55, 0.8], [530, 0, 0.62, 0.15], [580, 0.8, 0.72, 0], [610, 0.92, 0.42, 0], [645, 0.82, 0.05, 0.05], [780, 0.55, 0, 0]], k = 1, a, b;
    nm = Math.max(380, Math.min(780, nm));
    while (nm > s[k][0]) k += 1;
    a = s[k - 1]; b = s[k];
    return "rgb(" + [1, 2, 3].map(function (i) { return Math.round(255 * (a[i] + (nm - a[0]) / (b[0] - a[0]) * (b[i] - a[i]))); }).join(",") + ")";
  }

  function sine(nm, v) { return nm * v.lines / 1e6; }
  function place(nm, v) { return v.length * Math.tan(Math.asin(sine(nm, v))); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var blue = place(BLUE, v), red = place(RED, v);
      return { blue: blue, red: red, worth: 1e6 / v.lines / v.length * Math.pow(Math.cos(Math.asin(sine(GREEN, v))), 3), say: red <= PAPER ? "fits" : blue <= PAPER ? "part" : "none" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', end = X0 + K * v.length, up = BASE - K * PAPER, k, a = place(400, v), b = place(700, v), x, w;
      function sight(nm, at) {
        var share = Math.min(1, PAPER / at);
        return line("", end, BASE, end - share * (end - X0), BASE - K * at * share, ' stroke-width="1.8" stroke-dasharray="5 3" style="stroke:' + colour(nm) + '"');
      }
      out += '<rect fill="none" class="ref" x="' + X0 + '" width="' + t.f2(end - X0) + '" y="' + t.f2(up) + '" height="' + t.f2(BASE + 8 - up) + '"/>';
      out += line("line", X0 - 14, BASE, end, BASE) + line("", X0, up, X0, BASE - 3, ' stroke="currentColor" stroke-width="4"') + sight(BLUE, m.blue) + sight(RED, m.red);
      out += line("", end, BASE - 14, end, BASE + 8, ' stroke="currentColor" stroke-width="4"');
      out += text("num", end + 6, BASE + 2, vi ? "màng" : "film", "start") + text("num", X0 - 5, BASE - 8, vi ? "khe" : "slit", "end") + text("num", (X0 + end) / 2, 135, t.num(v.length, 0) + " mm");
      out += text("num", X0, 18, vi ? "hộp nhìn từ trên xuống, thang đo 130 mm bên trái" : "the box from above, its scale of 130 mm at the left", "start");
      for (k = 0; k < STRIPS; k += 1) {
        x = a + (b - a) * k / STRIPS; w = Math.min(PAPER, x + (b - a) / STRIPS) - x;
        if (w > 0) out += '<rect x="' + t.f2(S0 + S * x) + '" width="' + t.f2(S * w + 0.3) + '" y="176" height="26" style="fill:' + colour(1e6 / v.lines * (x + w / 2) / Math.hypot(x + w / 2, v.length)) + '"/>';
      }
      out += line("axis", S0, 208, S0 + S * PAPER, 208);
      for (k = 0; k <= PAPER; k += 10) out += line("tick", S0 + S * k, 208, S0 + S * k, k % 50 ? 212 : 216) + (k % 50 ? "" : text("num", S0 + S * k, 230, t.num(k, 0)));
      [[BLUE, m.blue], [RED, m.red]].forEach(function (c) {
        if (c[1] <= PAPER) out += line("line", S0 + S * c[1], 170, S0 + S * c[1], 206) + text("num", S0 + S * c[1], 165, String(c[0]));
      });
      return out + text("num", X0, 262, vi ? "màu: nm; thang đo: mm" : "colours: nm; scale: mm", "start") + text("num", 440, 262, vi ? "thang đo hết ở 130 mm" : "the scale ends at 130 mm", "end");
    },
  };
})());

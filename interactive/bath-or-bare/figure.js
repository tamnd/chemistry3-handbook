/* F2, chapter 6: the temperature from the heater through the glass into the liquid. The reader chooses plate or bath, still or
   stirred, and the power. The liquid in the middle stays at 60 °C. The still twin is figs/F2/f2-06-bath-or-bare.py. */
chbFigure("bath-or-bare", (function () {
  var W = 420, H = 236, X0 = 44, G0 = 130, G1 = 210, X1 = 408, Y0 = 200, Y1 = 26, LIQUID = 60, GLASS = 1.2 / 0.002;

  function py(t) { return Y0 - (t - 40) / 160 * (Y0 - Y1); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 72%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '" ' + (extra || "") + ">" + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var area = v.bath ? 0.015 : 0.005, film = v.stir ? 1000 : 200;
      var inner = LIQUID + v.p / (film * area), outer = inner + v.p / (GLASS * area);
      return { inner: inner, outer: outer, say: inner > 100 ? "boil" : inner - LIQUID < 15 ? "mild" : "hidden" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], colour = v.bath ? "#3B78A8" : "#B3471B", d, k, x, g, layer = v.stir ? 24 : 70;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + G0 + '" y="' + Y1 + '" width="' + (G1 - G0) + '" height="' + (Y0 - Y1) + '" fill="#8A949E" fill-opacity="0.28"/>');
      out.push('<rect x="' + G1 + '" y="' + Y1 + '" width="' + (X1 - G1) + '" height="' + (Y0 - Y1) + '" fill="#3B78A8" fill-opacity="0.14"/>');
      for (g = 40; g <= 200; g += 40) {
        out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + py(g).toFixed(1) + '" y2="' + py(g).toFixed(1) + '"/>');
        out.push(text("tick", X0 - 5, py(g) + 4, g, "end"));
      }
      out.push(text("lab", 4, 15, "°C", "start"));
      out.push(text("lab", (X0 + G0) / 2, Y0 + 20, v.bath ? (vi ? "bể" : "bath") : (vi ? "bếp" : "plate")));
      out.push(text("lab", (G0 + G1) / 2, Y0 + 20, vi ? "thuỷ tinh" : "glass"));
      out.push(text("lab", (G1 + X1) / 2, Y0 + 20, vi ? "chất lỏng" : "liquid"));
      d = "M" + G0 + " " + py(m.outer).toFixed(1) + "L" + G1 + " " + py(m.inner).toFixed(1);
      for (k = 1; k <= 20; k++) {
        x = 1 - k / 20;
        d += "L" + (G1 + layer * k / 20).toFixed(1) + " " + py(LIQUID + (m.inner - LIQUID) * x * x).toFixed(1);
      }
      d += "L" + X1 + " " + py(LIQUID).toFixed(1);
      out.push('<path fill="none" stroke-width="2.6" ' + ink("stroke", colour) + ' d="' + d + '"/>');
      out.push('<circle ' + ink("fill", colour) + ' cx="' + G0 + '" cy="' + py(m.outer).toFixed(1) + '" r="4.5"/>');
      out.push('<circle ' + ink("fill", colour) + ' cx="' + G1 + '" cy="' + py(m.inner).toFixed(1) + '" r="4.5"/>');
      out.push(text("lab", G0 - 8, py(m.outer) - 6, Math.round(m.outer) + " °C", "end", ink("fill", colour)));
      out.push(text("lab", G1 + 9, py(m.inner) - 6, Math.round(m.inner) + " °C", "start", ink("fill", colour)));
      out.push(text("lab", X1 - 8, py(LIQUID) + 18, "60 °C", "end", ink("fill", colour)));
      return out.join("");
    },
  };
})());

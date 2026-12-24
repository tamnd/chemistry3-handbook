/* E2, chapter 3: a column of sixty molecules under its own weight, and the pressure against the height; see figure.yaml. */
chbFigure("climb-the-air", (function () {
  var W = 460, H = 300, X0 = 40, X1 = 150, G0 = 236, G1 = 440, Y0 = 256, Y1 = 34, TOP = 24, N = 60, P0 = 1013.25;
  var RED = "#BE123C", TEAL = "#0F6868", COLD = "#1D4ED8", WARM = "#B45309";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function scale(kelvin) { return 8.314 * kelvin / (0.02897 * 9.81) / 1000; }              // km
  function py(z) { return Y0 - (Y0 - Y1) * z / TOP; }
  function px(p) { return G0 + (G1 - G0) * p / 1100; }
  function place(k, s) { return -s * Math.log(1 - (k + 0.5) / N); }                        // sixty equal steps of the mass

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = scale(v.kelvin), share = Math.exp(-v.z / s);
      return { pressure: P0 * share, above: 100 * share, scale: s,
        say: v.z === 0 ? "ground" : share > 0.55 ? "low" : share >= 0.45 ? "half" : share > 0.12 ? "high" : "top" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, z, up = 0, d = "", y = py(v.z);
      var share = (v.kelvin - 200) / 100, tone = share < 0.5 ? COLD : WARM;
      out += '<rect x="' + X0 + '" y="' + Y1 + '" width="' + (X1 - X0) + '" height="' + (Y0 - Y1) + '" fill="' + tone + '" fill-opacity="0.1"/>';
      for (k = 0; k < N; k++) {
        z = place(k, m.scale);
        if (z > v.z) up += 1;
        if (z > TOP - 0.4) continue;
        out += '<circle r="2.7" ' + ink("fill", z > v.z ? RED : tone) + ' cx="' + t.f2(X0 + 7 + (X1 - X0 - 14) * ((0.09 + 0.618034 * k) % 1)) + '" cy="' + t.f2(py(z) - 1) + '"/>';
      }
      for (k = 0; k <= TOP; k += 4) {
        out += '<line class="tick" x1="' + (X0 - 4) + '" y1="' + py(k) + '" x2="' + X0 + '" y2="' + py(k) + '"/>' + text(X0 - 8, py(k) + 4, t.num(k, 0), "end");
        out += '<line class="tick" x1="' + (G0 - 4) + '" y1="' + py(k) + '" x2="' + G0 + '" y2="' + py(k) + '"/>';
      }
      for (k = 0; k <= 1000; k += 250) out += '<line class="tick" x1="' + px(k) + '" y1="' + Y0 + '" x2="' + px(k) + '" y2="' + (Y0 + 4) + '"/>' + text(px(k), Y0 + 17, t.num(k, 0));
      for (z = 0; z <= TOP; z += 0.5) d += (z ? "L" : "M") + t.f2(px(P0 * Math.exp(-z / m.scale))) + " " + t.f2(py(z));
      out += '<path fill="none" stroke-width="2.2" ' + ink("stroke", TEAL) + ' d="' + d + '"/>';
      out += '<path class="axis" fill="none" d="M' + X0 + " " + Y1 + "V" + Y0 + "H" + X1 + "V" + Y1 + "M" + G0 + " " + Y1 + "V" + Y0 + "H" + G1 + '"/>';
      out += '<line stroke-width="1.6" stroke-dasharray="6 4" ' + ink("stroke", RED) + ' x1="' + X0 + '" y1="' + t.f2(y) + '" x2="' + t.f2(px(m.pressure)) + '" y2="' + t.f2(y) + '"/>';
      out += '<circle r="5" ' + ink("fill", RED) + ' cx="' + t.f2(px(m.pressure)) + '" cy="' + t.f2(y) + '"/>';
      out += text((X1 + G0) / 2, y - 7, vi ? up + " ở trên" : up + " above") + (v.z > 0.9 ? text((X1 + G0) / 2, y + 16, vi ? (N - up) + " ở dưới" : (N - up) + " below") : "");
      out += text(8, 18, vi ? "độ cao, km" : "height, km", "start") + text(G1, 292, vi ? "áp suất, hPa" : "pressure, hPa", "end");
      return out + text((X0 + X1) / 2, 278, vi ? N + " phân tử" : N + " molecules");
    },
  };
})());

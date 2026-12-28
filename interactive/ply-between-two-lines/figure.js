/* M3, chapter 12: the two limits of a pair against the share of the threads. Computed, see figure.yaml. */
chbFigure("ply-between-two-lines", (function () {
  var W = 440, H = 320, RESIN = 3, LINE = "#7C3AED", PULL = "#1D4ED8", FIBRE = "#B45309", X0 = 52, X1 = 330, Y0 = 264, Y1 = 44;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function up(s, e) { return s * e + (1 - s) * RESIN; }
  function low(s, e) { return e * RESIN / (s * RESIN + (1 - s) * e); }
  function px(s) { return X0 + (X1 - X0) * s; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.share / 100, a = up(s, v.fibre), b = low(s, v.fibre);
      return { up: a, low: b, load: 100 * s * v.fibre / a, say: v.share === 0 ? "bare" : v.share >= 80 ? "packed" : a < 2 * b ? "close" : "apart" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], d = "", i, s = v.share / 100;
      var top = v.fibre <= 50 ? 50 : v.fibre <= 100 ? 100 : v.fibre <= 200 ? 200 : 400, bar = (Y0 - Y1) * m.load / 100;
      function py(e) { return Y0 - (Y0 - Y1) * e / top; }
      for (i = 0; i <= 4; i++) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + py(top * i / 4) + '" x2="' + X1 + '" y2="' + py(top * i / 4) + '"/><text class="num" x="' + (X0 - 6) + '" y="' + (py(top * i / 4) + 4) + '" text-anchor="end">' + t.num(top * i / 4, top === 50 && i % 2 ? 1 : 0) + "</text>");
        out.push('<text class="num" x="' + px(i / 4) + '" y="' + (Y0 + 16) + '" text-anchor="middle">' + 25 * i + "</text>");
      }
      out.push('<path class="axis" d="M' + X0 + " " + (Y1 - 6) + "V" + Y0 + "H" + (X1 + 6) + '"/>');
      for (i = 0; i <= 100; i++) d += (i ? "L" : "M") + t.f2(px(i / 100)) + " " + t.f2(py(low(i / 100, v.fibre)));
      out.push('<path fill="none" stroke-width="2.4" ' + ink("stroke", LINE) + ' d="' + d + '"/><path fill="none" stroke-width="2.4" ' + ink("stroke", LINE) + ' d="M' + px(0) + " " + t.f2(py(RESIN)) + "L" + px(1) + " " + t.f2(py(v.fibre)) + '"/>');
      out.push('<line stroke-width="1.6" stroke-dasharray="5 4" ' + ink("stroke", PULL) + ' x1="' + t.f2(px(s)) + '" y1="' + t.f2(py(m.up)) + '" x2="' + t.f2(px(s)) + '" y2="' + t.f2(py(m.low)) + '"/>');
      out.push('<circle r="5" cx="' + t.f2(px(s)) + '" cy="' + t.f2(py(m.up)) + '" ' + ink("fill", PULL) + '/><circle r="5" cx="' + t.f2(px(s)) + '" cy="' + t.f2(py(m.low)) + '" ' + ink("fill", PULL) + "/>");
      out.push('<text class="lab" x="' + (X0 - 40) + '" y="24">' + (vi ? "môđun, GPa" : "modulus, GPa") + '</text><text class="lab" x="' + (X0 + X1) / 2 + '" y="304" text-anchor="middle">' + (vi ? "phần thể tích của sợi, %" : "share of the threads, %") + "</text>");
      out.push('<rect x="366" y="' + Y1 + '" width="34" height="' + (Y0 - Y1) + '" fill="#8BA888" fill-opacity="0.45" stroke-width="1.2" ' + ink("stroke", "#4B5563") + '/><rect x="366" y="' + t.f2(Y0 - bar) + '" width="34" height="' + t.f2(bar) + '" fill="' + FIBRE + '" fill-opacity="0.55" stroke-width="1.2" ' + ink("stroke", FIBRE) + "/>");
      out.push('<text class="lab" x="383" y="24" text-anchor="middle">' + (vi ? "tải trên sợi" : "load on threads") + '</text><text class="num" x="383" y="' + (Y0 + 16) + '" text-anchor="middle">' + t.num(m.load, 0) + "%</text>");
      return out.join("");
    },
  };
})());

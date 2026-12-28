/* M3, chapter 12: four sheets of threads and the modulus of the stack for each direction of the pull. Computed, see figure.yaml. */
chbFigure("ply-turn-the-pull", (function () {
  var W = 440, H = 320, E1 = 210, E2 = 7.3, G = 5.15, N = 0.26, CARBON = "#374151", LINE = "#7C3AED", PULL = "#1D4ED8", CX = 298, CY = 156, SCALE = 128 / 210;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 70%, var(--ink, #1a1a1a))"'; }
  /* the five numbers of a sheet that do not change when it turns */
  var D = 1 - N * N * E2 / E1, A = E1 / D, B = E2 / D, C = N * E2 / D;
  var U1 = (3 * A + 3 * B + 2 * C + 4 * G) / 8, U2 = (A - B) / 2, U3 = (A + B - 2 * C - 4 * G) / 8, U4 = (A + B + 6 * C - 4 * G) / 8, U5 = (A + B - 2 * C + 4 * G) / 8;
  function modulus(turn, pull) {
    var c2 = 0, s2 = 0, c4 = 0, s4 = 0, k, a, xx, yy, xy, ss, xs, ys;
    for (k = 0; k < 4; k++) {
      a = (turn * k - pull) * Math.PI / 180;
      c2 += Math.cos(2 * a) / 4; s2 += Math.sin(2 * a) / 4; c4 += Math.cos(4 * a) / 4; s4 += Math.sin(4 * a) / 4;
    }
    xx = U1 + U2 * c2 + U3 * c4; yy = U1 - U2 * c2 + U3 * c4; xy = U4 - U3 * c4; ss = U5 - U3 * c4; xs = U2 * s2 / 2 + U3 * s4; ys = U2 * s2 / 2 - U3 * s4;
    return (xx * (yy * ss - ys * ys) - xy * (xy * ss - ys * xs) + xs * (xy * ys - yy * xs)) / (yy * ss - ys * ys);
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var here = modulus(v.turn, v.pull), best = 0, worst = 1e9, k, e;
      for (k = 0; k < 36; k++) { e = modulus(v.turn, 5 * k); best = Math.max(best, e); worst = Math.min(worst, e); }
      return { here: here, best: best, worst: worst, say: best < 1.02 * worst ? "even" : here >= 60 ? "along" : here < 30 ? "resin" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, j, i, a, d, x0, y0, u, w, p, q, e;
      function at(uu, ww) { return t.f2(x0 + 78 * uu + 34 * ww) + " " + t.f2(y0 - 36 * ww); }
      for (k = 0; k < 4; k++) {
        x0 = 12; y0 = 72 + 62 * k; a = v.turn * k * Math.PI / 180;
        out.push('<path fill="#8BA888" fill-opacity="0.4" stroke-width="1" ' + ink("stroke", CARBON) + ' d="M' + at(0, 0) + "L" + at(1, 0) + "L" + at(1, 1) + "L" + at(0, 1) + 'Z"/>');
        d = "";
        for (j = -7; j <= 7; j++) {
          p = q = null;
          for (i = -40; i <= 40; i++) {
            u = 0.5 - 0.12 * j * Math.sin(a) + i / 40 * Math.cos(a); w = 0.5 + 0.12 * j * Math.cos(a) + i / 40 * Math.sin(a);
            if (u > 0.03 && u < 0.97 && w > 0.04 && w < 0.96) { if (!p) p = [u, w]; q = [u, w]; }
          }
          if (p && p !== q) d += "M" + at(p[0], p[1]) + "L" + at(q[0], q[1]);
        }
        out.push('<path fill="none" stroke-width="1.7" ' + ink("stroke", CARBON) + ' d="' + d + '"/><text class="num" x="122" y="' + (y0 - 8) + '">' + (v.turn * k) % 180 + "°</text>");
      }
      out.push('<circle class="grid" fill="none" cx="' + CX + '" cy="' + CY + '" r="' + t.f2(100 * SCALE) + '"/><circle class="grid" fill="none" cx="' + CX + '" cy="' + CY + '" r="' + t.f2(200 * SCALE) + '"/>');
      out.push('<text class="num" x="' + (CX + 4) + '" y="' + t.f2(CY - 100 * SCALE - 4) + '">100</text><text class="num" x="' + (CX + 4) + '" y="' + t.f2(CY - 200 * SCALE + 14) + '">200 GPa</text>');
      d = "";
      for (i = 0; i < 180; i++) {
        e = modulus(v.turn, 2 * i) * SCALE; a = 2 * i * Math.PI / 180;
        d += (i ? "L" : "M") + t.f2(CX + e * Math.cos(a)) + " " + t.f2(CY - e * Math.sin(a));
      }
      out.push('<path fill="' + LINE + '" fill-opacity="0.12" stroke-width="2.4" ' + ink("stroke", LINE) + ' d="' + d + 'Z"/>');
      a = v.pull * Math.PI / 180;
      [1, -1].forEach(function (s) {
        var c = s * Math.cos(a), z = -s * Math.sin(a), r = 134, x = CX + r * c, y = CY + r * z;
        out.push('<path fill="none" stroke-width="2.4" ' + ink("stroke", PULL) + ' d="M' + t.f2(CX + 10 * c) + " " + t.f2(CY + 10 * z) + "L" + t.f2(x) + " " + t.f2(y) + "M" + t.f2(x - 9 * c - 5 * z) + " " + t.f2(y - 9 * z + 5 * c) + "L" + t.f2(x) + " " + t.f2(y) + "L" + t.f2(x - 9 * c + 5 * z) + " " + t.f2(y - 9 * z - 5 * c) + '"/>');
        out.push('<circle r="5" cx="' + t.f2(CX + m.here * SCALE * c) + '" cy="' + t.f2(CY + m.here * SCALE * z) + '" ' + ink("fill", PULL) + "/>");
      });
      out.push('<text class="lab" x="' + CX + '" y="312" text-anchor="middle">' + (vi ? "môđun theo từng hướng trong mặt phẳng" : "modulus for each direction in the plane") + "</text>");
      return out.join("");
    },
  };
})());

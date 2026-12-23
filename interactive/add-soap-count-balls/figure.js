/* E1, chapter 1: single molecules and balls while surfactant goes into water, with the model of two straight lines. The
   numbers are in figure.yaml. The still twin is figs/E1/e1-01-add-soap-count-balls.py. */
chbFigure("add-soap-count-balls", (function () {
  var W = 420, H = 210, CMC = 8.2, BLUE = "#1D4ED8", BROWN = "#B45309";
  var SPOT = [[30, 40, 20], [150, 32, 170], [26, 150, -30], [168, 160, 200], [30, 95, 90], [172, 96, 90], [82, 26, 10], [100, 176, -10]];
  var X0 = 238, X1 = 408, Y0 = 170, Y1 = 30;

  function X(a) { return X0 + (X1 - X0) * a / 24; }
  function Y(a) { return Y0 - (Y0 - Y1) * a / 17; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }

  // a head at (x, y) with its tail in the direction a, in degrees; the tail is a zigzag of the length L
  function molecule(x, y, a, L, hex) {
    var u = [Math.cos(a * Math.PI / 180), -Math.sin(a * Math.PI / 180)], d = "", k, s, w;
    for (k = 0; k <= 7; k++) {
      s = 5 + L * k / 7;
      w = k === 0 ? 0 : k % 2 ? 2 : -2;
      d += (k ? " L" : "M") + (x + s * u[0] - w * u[1]).toFixed(1) + "," + (y + s * u[1] + w * u[0]).toFixed(1);
    }
    return '<path class="axis" fill="none" d="' + d + '"/><circle r="5.5" ' + ink("fill", hex) + ' cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '"/><path stroke="#fff" stroke-width="1.4" d="M' +
      (x - 3).toFixed(1) + "," + y.toFixed(1) + " h6" + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { single: Math.min(v.add, CMC), balls: Math.max(0, v.add - CMC), say: v.add === 0 ? "none" : v.add <= CMC ? "few" : v.add < 12 ? "first" : "many" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k, a, n, r;
      out.push('<rect x="6" y="8" width="194" height="190" rx="4" fill="#0284C7" fill-opacity="0.13"/>');
      for (k = 0; k < Math.round(m.single); k++) out.push(molecule(SPOT[k][0], SPOT[k][1], SPOT[k][2], 24, BLUE));
      n = Math.round(v.add) - Math.round(m.single);              // all of these in one ball, which grows
      r = n < 8 ? 34 : 46;                                      // a few of them stand closer together
      for (k = 0; k < n; k++) {
        a = 90 - 360 * k / n;
        out.push(molecule(102 + r * Math.cos(a * Math.PI / 180), 100 - r * Math.sin(a * Math.PI / 180), a + 180, r < 40 || k % 2 ? 24 : 34, BROWN));
      }

      for (k = 0; k <= 24; k += 8) {
        out.push('<line class="tick" x1="' + X(k).toFixed(1) + '" x2="' + X(k).toFixed(1) + '" y1="' + Y0 + '" y2="' + (Y0 + 4) + '"/>');
        out.push(text("num", X(k), Y0 + 16, k));
        if (k < 17) {
          out.push('<line class="tick" x1="' + (X0 - 4) + '" x2="' + X0 + '" y1="' + Y(k).toFixed(1) + '" y2="' + Y(k).toFixed(1) + '"/>');
          out.push(text("num", X0 - 8, Y(k) + 4, k, "end"));
        }
      }
      out.push('<path class="axis" fill="none" d="M' + X0 + "," + (Y1 - 6) + " V" + Y0 + " H" + (X1 + 4) + '"/>');
      out.push('<path fill="none" stroke-width="2.2" ' + ink("stroke", BLUE) + ' d="M' + X(0) + "," + Y(0) + " L" + X(CMC).toFixed(1) + "," + Y(CMC).toFixed(1) + " H" + X1 + '"/>');
      out.push('<path fill="none" stroke-width="2.2" stroke-dasharray="4 3" ' + ink("stroke", BROWN) + ' d="M' + X(0) + "," + Y0 + " H" + X(CMC).toFixed(1) + " L" + X1 + "," + Y(24 - CMC).toFixed(1) + '"/>');
      out.push('<line class="tick" stroke-dasharray="2 3" x1="' + X(v.add).toFixed(1) + '" x2="' + X(v.add).toFixed(1) + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      out.push('<circle r="4.5" ' + ink("fill", BLUE) + ' cx="' + X(v.add).toFixed(1) + '" cy="' + Y(m.single).toFixed(1) + '"/>');
      out.push('<circle r="4.5" ' + ink("fill", BROWN) + ' cx="' + X(v.add).toFixed(1) + '" cy="' + Y(m.balls).toFixed(1) + '"/>');
      out.push('<text class="lab" x="' + (X0 + 8) + '" y="' + (Y1 - 8) + '"><tspan ' + ink("fill", BLUE) + ">" + (vi ? "đơn lẻ" : "single") + '</tspan><tspan dx="12" ' + ink("fill", BROWN) + ">" + (vi ? "trong quả cầu" : "in balls") + "</tspan></text>");
      out.push(text("lab", (X0 + X1) / 2, Y0 + 34, vi ? "lượng thêm vào" : "surfactant added"));
      return out.join("");
    },
  };
})());

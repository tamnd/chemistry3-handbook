/* S13, chapter 1: the voltage of two plates steers the green spot; see figure.yaml. The colours are those of figs/S13/_s13.py
   and _s13_01.py, mixed with the ink of the page so that they are light on a dark page. */
chbFigure("steer-the-spot", (function () {
  var W = 400, H = 200, MINUS = "#1D4ED8", PLUS = "#BE123C", GLOW = "#15803D", METAL = "#6B7280";
  var Y = 100, X0 = 70, X1 = 160, XE = 330, MM = 9;      // the middle line, the plates, the scale, pixels for one millimetre

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function sign(x, y, plus) {
    var s = '<circle cx="' + x + '" cy="' + y + '" r="6" ' + ink("fill", plus ? PLUS : MINUS) + "/>" +
      '<line x1="' + (x - 3.4) + '" y1="' + y + '" x2="' + (x + 3.4) + '" y2="' + y + '" stroke="#fff" stroke-width="1.6"/>';
    return plus ? s + '<line x1="' + x + '" y1="' + (y - 3.4) + '" x2="' + x + '" y2="' + (y + 3.4) + '" stroke="#fff" stroke-width="1.6"/>' : s;
  }
  function plate(y, s) {
    var out = '<rect x="' + X0 + '" y="' + (y - 5) + '" width="' + (X1 - X0) + '" height="10" rx="1.5" fill-opacity=".35" stroke-width="1" ' +
      'stroke="currentColor" fill="' + METAL + '"/>', i;
    if (s !== 0) for (i = 0; i < 5; i++) out += sign(X0 + (X1 - X0) * (i + 0.5) / 5, y, s > 0);
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var shift = 8 * v.u / 225;
      return { shift: shift, size: Math.abs(shift), say: v.u === 0 ? "rest" : v.u > 0 ? "up" : "down" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, y, x;
      var k = m.shift * MM / (XE - (X0 + X1) / 2), pts = [[14, Y], [X0, Y]];
      out.push('<line class="ref" x1="' + X1 + '" y1="' + Y + '" x2="' + XE + '" y2="' + Y + '"/>');
      out.push(plate(Y - 52, v.u) + plate(Y + 52, -v.u));
      out.push('<line x1="' + XE + '" y1="' + (Y - 9 * MM) + '" x2="' + XE + '" y2="' + (Y + 9 * MM) + '" stroke="currentColor"/>');
      for (i = -8; i <= 8; i++) {
        y = Y - i * MM;
        out.push('<line x1="' + XE + '" y1="' + y + '" x2="' + (XE + (i % 4 ? 4 : 8)) + '" y2="' + y + '" stroke="currentColor"/>');
        if (i % 4 === 0) out.push('<text class="lab" x="' + (XE + 14) + '" y="' + (y + 4) + '">' + String(i).replace("-", "−") +
          (i === 8 ? " mm" : "") + "</text>");
      }
      // the ray: a parabola between the plates, then a straight line that seems to come from the middle of the plates
      for (i = 1; i <= 16; i++) {
        x = i / 16;
        pts.push([X0 + (X1 - X0) * x, Y - k * (X1 - X0) * x * x / 2]);
      }
      pts.push([XE, Y - m.shift * MM]);
      out.push('<polyline fill="none" stroke-width="2" ' + ink("stroke", MINUS) + ' points="' +
        pts.map(function (p) { return t.f2(p[0]) + "," + t.f2(p[1]); }).join(" ") + '"/>');
      out.push('<circle r="5" ' + ink("fill", GLOW) + ' cx="' + XE + '" cy="' + t.f2(Y - m.shift * MM) + '"/>');
      return out.join("");
    },
  };
})());

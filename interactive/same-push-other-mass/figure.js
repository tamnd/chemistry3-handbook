/* S13, chapter 1: the same two plates and the same speed, and you choose the mass and the charge; see figure.yaml. Plus is red
   and minus is blue, each with its sign (figs/S13/_s13.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("same-push-other-mass", (function () {
  var W = 400, H = 220, MINUS = "#1D4ED8", PLUS = "#BE123C", METAL = "#6B7280";
  var Y = 110, X0 = 60, X1 = 150, XE = 330, ONE = 11;     // the middle line, the plates, the scale, pixels for one step

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function ball(x, y, r, q) {
    var w = r * 0.55, s = '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" ' + ink("fill", q > 0 ? PLUS : q < 0 ? MINUS : METAL) + "/>";
    if (q !== 0) s += '<line x1="' + (x - w) + '" y1="' + y + '" x2="' + (x + w) + '" y2="' + y + '" stroke="#fff" stroke-width="1.8"/>';
    if (q > 0) s += '<line x1="' + x + '" y1="' + (y - w) + '" x2="' + x + '" y2="' + (y + w) + '" stroke="#fff" stroke-width="1.8"/>';
    return s;
  }
  function plate(y, s) {
    var out = '<rect x="' + X0 + '" y="' + (y - 5) + '" width="' + (X1 - X0) + '" height="10" rx="1.5" fill-opacity=".35" stroke-width="1" ' +
      'stroke="currentColor" fill="' + METAL + '"/>', i;
    for (i = 0; i < 5; i++) out += ball(X0 + (X1 - X0) * (i + 0.5) / 5, y, 6, s);
    return out;
  }
  // a parabola between the plates, then a straight line that seems to come from the middle of the plates
  function path(bend, f2) {
    var k = bend * ONE / (XE - (X0 + X1) / 2), pts = [[14, Y], [X0, Y]], i, x;
    for (i = 1; i <= 16; i++) {
      x = i / 16;
      pts.push([X0 + (X1 - X0) * x, Y - k * (X1 - X0) * x * x / 2]);
    }
    pts.push([XE, Y - bend * ONE]);
    return pts.map(function (p) { return f2(p[0]) + "," + f2(p[1]); }).join(" ");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var bend = v.charge === 0 ? 0 : -4 * v.charge / v.mass, ratio = v.charge === 0 ? 0 : v.mass / Math.abs(v.charge);
      return { bend: bend, ratio: ratio, mass: v.mass, q: v.charge,
        say: v.charge === 0 ? "none" : Math.abs(bend - 4) < 1e-9 && v.mass > 1 ? "same" : bend > 0 ? "up" : "down" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, y;
      out.push(plate(Y - 58, 1) + plate(Y + 58, -1));
      out.push('<line x1="' + XE + '" y1="' + (Y - 8.6 * ONE) + '" x2="' + XE + '" y2="' + (Y + 8.6 * ONE) + '" stroke="currentColor"/>');
      for (i = -8; i <= 8; i++) {
        y = Y - i * ONE;
        out.push('<line x1="' + XE + '" y1="' + y + '" x2="' + (XE + (i % 4 ? 4 : 8)) + '" y2="' + y + '" stroke="currentColor"/>');
        if (i % 4 === 0) out.push('<text class="lab" x="' + (XE + 22) + '" y="' + (y + 4) + '">' + String(i).replace("-", "−") + "</text>");
      }
      out.push('<polyline class="ref" fill="none" stroke-dasharray="4 3" points="' + path(4, t.f2) + '"/>');
      out.push('<polyline fill="none" stroke-width="2" ' + ink("stroke", v.charge > 0 ? PLUS : v.charge < 0 ? MINUS : METAL) + ' points="' +
        path(m.bend, t.f2) + '"/>');
      out.push(ball(XE, Number(t.f2(Y - m.bend * ONE)), Number(t.f2(6 + 1.1 * Math.sqrt(8 * v.mass) / 1.6)), v.charge));
      return out.join("");
    },
  };
})());

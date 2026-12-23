/* O1, chapter 2: a chain grows by one CH2 at a time, and its boiling point climbs. The values are data/O1/families-nist, in degrees
   Celsius. The still twin is figs/O1/o1-02-family-ladder.py. */
chbFigure("family-slider", (function () {
  var W = 440, H = 270, X0 = 48, X1 = 262, Y0 = 232, Y1 = 14, LOW = -180, HIGH = 260;
  var FAMILY = [
    { colour: "#475569", end: "", first: "CH_4", t: [-162.1, -88.5, -42.0, -0.1, 36.1, 68.8, 98.4, 125.6, 150.7, 174.1, 194.9, 215.9] },
    { colour: "#1D4ED8", end: "OH", first: "CH_3OH", t: [64.7, 78.4, 97.2, 117.5, 137.9, 156.9, 174.9, 194.9, 211.9, 231.9] },
    { colour: "#BE123C", end: "acid", first: "HCOOH", t: [100.8, 118.1, 140.9, 162.9, 185.9, 203.9] }
  ];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function px(n) { return X0 + (X1 - X0) * (n - 0.5) / 12; }
  function py(y) { return Y0 - (Y0 - Y1) * (y - LOW) / (HIGH - LOW); }
  function small(s) { return s.replace(/_(\d)/g, '<tspan class="sub" dy="3">$1</tspan><tspan dy="-3">\u200b</tspan>'); }
  function chain(f, n, t) {
    // n carbon atoms in a zigzag, upright on the free side of the picture; the group sits at the top
    var L = 17, x = 345, y = Y0 - 12, p = [], out = [], k, q, c = ink("fill", f.colour);
    if (n === 1) return '<text class="lab" text-anchor="middle" ' + c.replace('style="', 'style="font-size:16px;') + ' x="350" y="130">' + small(f.first) + "</text>";
    for (k = 0; k < n; k++) p.push([x + (k % 2 ? 8.5 : 0), y - k * L * 0.866]);
    q = p[n - 1];
    var side = n % 2 ? 1 : -1, up = [q[0] + side * 8.5, q[1] - L * 0.866];
    out.push('<path class="line" d="M' + p.map(function (a) { return t.f2(a[0]) + "," + t.f2(a[1]); }).join("L") + (f.end ? "L" + t.f2(up[0]) + "," + t.f2(up[1] + (f.end === "OH" ? 5 : 5)) : "") + '"/>');
    if (f.end === "acid") {
      [-1.6, 1.6].forEach(function (d) {
        out.push('<line class="line" x1="' + t.f2(q[0]) + '" y1="' + t.f2(q[1] + d) + '" x2="' + t.f2(q[0] - side * 12) + '" y2="' + t.f2(q[1] + d) + '"/>');
      });
      out.push('<text class="lab" text-anchor="middle" ' + c + ' x="' + t.f2(q[0] - side * 18) + '" y="' + t.f2(q[1] + 4) + '">O</text>');
    }
    if (f.end) out.push('<text class="lab" ' + c + ' x="' + t.f2(up[0] - 4) + '" y="' + t.f2(up[1] + 3) + '">OH</text>');
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = FAMILY[v.pick - 1], n = Math.min(v.n, f.t.length), step = n > 1 ? Math.round(f.t[n - 1] - f.t[n - 2]) : 0;
      return { shown: n, t: f.t[n - 1], step: step, say: v.n > n ? "end" : n === 1 ? "first" : "step" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], y, n;
      for (y = -150; y <= 250; y += 50) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(py(y)) + '" x2="' + X1 + '" y2="' + t.f2(py(y)) + '"/>');
        out.push('<text class="num" text-anchor="end" x="' + (X0 - 5) + '" y="' + t.f2(py(y) + 3.5) + '">' + t.num(y, 0) + "</text>");
      }
      for (n = 1; n <= 12; n++) out.push('<text class="num" text-anchor="middle" x="' + t.f2(px(n)) + '" y="' + (Y0 + 14) + '">' + n + "</text>");
      out.push('<path class="axis" d="M' + X0 + "," + Y1 + "V" + Y0 + "H" + X1 + '"/>');
      FAMILY.forEach(function (f, i) {
        var on = i === v.pick - 1;
        out.push('<path fill="none" stroke-width="' + (on ? 2 : 1.2) + '" ' + (on ? "" : 'stroke-opacity="0.45" ') + ink("stroke", f.colour) + ' d="M' +
          f.t.map(function (b, k) { return t.f2(px(k + 1)) + "," + t.f2(py(b)); }).join("L") + '"/>');
      });
      var g = FAMILY[v.pick - 1];
      if (m.shown > 1) out.push('<path class="ref" d="M' + t.f2(px(m.shown - 1)) + "," + t.f2(py(g.t[m.shown - 2])) + "H" + t.f2(px(m.shown)) + "V" + t.f2(py(m.t)) + '"/>');
      out.push('<circle ' + ink("fill", g.colour) + ' r="5" cx="' + t.f2(px(m.shown)) + '" cy="' + t.f2(py(m.t)) + '"/>');
      out.push('<text class="num" x="' + (X0 + 4) + '" y="' + (Y1 + 4) + '">°C</text>');
      out.push('<text class="num" text-anchor="middle" x="' + (X0 + X1) / 2 + '" y="' + (Y0 + 30) + '">C</text>');
      out.push(chain(g, m.shown, t));
      return out.join("");
    },
  };
})());

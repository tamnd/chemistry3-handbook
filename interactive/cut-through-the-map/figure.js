/* Q1, chapter 10: a line across the map of the sum, and the density along it; see figure.yaml. */
chbFigure("cut-through-the-map", (function () {
  var W = 400, H = 240, R = 2.49283, MORE = "#6D28D9", MUTED = "#6B7280", maps = null;
  var S = Math.exp(-R) * (1 + R + R * R / 3);

  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 80%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function sum(z, r) { var w = Math.exp(-Math.hypot(z + R / 2, r)) + Math.exp(-Math.hypot(z - R / 2, r)); return w * w / (2 * Math.PI * (1 + S)); }
  function half(z, r) { return (Math.exp(-2 * Math.hypot(z + R / 2, r)) + Math.exp(-2 * Math.hypot(z - R / 2, r))) / (2 * Math.PI); }
  // how much of the electron is in a thin slice at z, for one bohr of thickness
  function slice(d, z) {
    var n = 1200, h = 2.7 / n, s = 0, i, u, r;             // r = u^3 puts more rings near the axis, where the density has its point
    for (i = 0; i <= n; i++) { u = i * h; r = u * u * u; s += (i === 0 || i === n ? 1 : i % 2 ? 4 : 2) * d(z, r) * r * 3 * u * u; }
    return 2 * Math.PI * s * h / 3;
  }
  // the lines of the map: at each place on the axis the density only falls outwards, so halving finds the height of the line
  function lines() {
    var out = [], v, k, z, l, a, b, i, m, step = 0.02;
    for (k = 1; k < 8; k++) {
      v = 0.24 / Math.pow(2, k); l = [];
      for (z = -5; z <= 5 + step; z += step) {
        if (z <= 5 && sum(z, 0) > v) {
          a = 0; b = 6;
          for (i = 0; i < 30; i++) { m = (a + b) / 2; if (sum(z, m) > v) { a = m; } else { b = m; } }
          l.push([z, a]);
        } else if (l.length) { out.push(l); l = []; }
      }
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = slice(sum, v.z), b = slice(half, v.z);
      return { sum: a, half: b, say: Math.abs(a - b) < 0.004 ? "equal" : a > b ? "more" : "less" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", cx = 102, cy = 118, u = 20;
      maps = maps || lines();
      maps.forEach(function (l) {
        var up = l.map(function (q) { return t.f2(cx + u * q[0]) + "," + t.f2(cy - u * q[1]); });
        var down = l.slice().reverse().map(function (q) { return t.f2(cx + u * q[0]) + "," + t.f2(cy + u * q[1]); });
        out.push('<polygon fill-opacity="0.08" stroke-width="1" ' + mix("fill", MORE) + " " + mix("stroke", MORE).replace(/ style=".*"/, "") + ' points="' + up.concat(down).join(" ") + '"/>');
      });
      [["A", -1], ["B", 1]].forEach(function (q) {
        var x = t.f2(cx + q[1] * u * R / 2);
        out.push('<circle fill="currentColor" r="3" cx="' + x + '" cy="' + cy + '"/>' + text(x, cy + 17, q[0]));
      });
      out.push('<line stroke="currentColor" stroke-width="2" x1="' + t.f2(cx + u * v.z) + '" y1="30" x2="' + t.f2(cx + u * v.z) + '" y2="206"/>');
      // the density on the line; the height of the picture is 0.17 electron per cubic bohr
      function curve(d) {
        var l = [], r;
        for (r = -3.6; r <= 3.601; r += 0.03) { l.push(t.f2(302 + 24 * r) + "," + t.f2(200 - 1000 * d(v.z, Math.abs(r)))); }
        return l.join(" ");
      }
      out.push('<line class="ref" x1="212" y1="200" x2="392" y2="200"/>');
      out.push('<polyline fill="none" stroke-width="1.6" stroke-dasharray="5 3" stroke="' + MUTED + '" points="' + curve(half) + '"/>');
      out.push('<polyline fill="none" stroke-width="2.2" ' + mix("stroke", MORE) + ' points="' + curve(sum) + '"/>');
      out.push(text(302, 22, vi ? "mật độ trên đường này" : "density on the line") + text(cx, 22, vi ? "bản đồ của tổng" : "map of the sum"));
      out.push(text(302, 220, vi ? "từ mép này sang mép kia" : "from edge to edge"));
      return out.join("");
    },
  };
})());

/* P2, chapter 12: a drop on iron. The reader asks how much oxygen reaches one place on the metal. */
chbFigure("oxygen-under-drop", (function () {
  var W = 420, H = 300, TEAL = "var(--accent, #0f6868)", ANGLE = Math.PI / 4, D = 2.0e-9, MM = 22, X0 = W / 2, Y0 = 112, AX = 278, TALL = 88, TOP = 60;

  function text(cls, x, y, s, anchor) {
    return '<text class="' + cls + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(x1, y1, x2, y2, colour, w, more) {
    return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke="' + colour + '" stroke-width="' + w + '"' + (more || "") + "/>";
  }
  function head(x, y, dx, dy, colour) {
    return '<polygon points="' + (x + 7 * dx) + "," + (y + 7 * dy) + " " + (x - 4 * dy) + "," + (y - 4 * dx) + " " + (x + 4 * dy) + "," + (y + 4 * dx) + '" fill="' + colour + '"/>';
  }
  // the arc through both rims that belongs to the angle; all places on it have the same oxygen
  function arc(half, angle) {
    var r = half / Math.sin(angle), n = 48, out = [], i, s;
    for (i = 0; i <= n; i++) {
      s = angle * (2 * i / n - 1);
      out.push((X0 + MM * r * Math.sin(s)).toFixed(1) + " " + (Y0 - MM * (r * Math.cos(s) - r * Math.cos(angle))).toFixed(1));
    }
    return "M" + out.join("L");
  }
  function layer(half, x) { return ANGLE * (half * half - x * x) / (2 * half); }        // mm
  function flow(half, x, air) { return D * 0.28 * air / 21 / (layer(half, x) * 1e-3) * 1e7; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.half * v.place / 100, j = flow(v.half, x, v.air);
      return { layer: layer(v.half, x), flow: j, times: v.air > 0 ? j / flow(v.half, 0, v.air) : 0,
        say: v.air <= 0 ? "none" : v.place >= 70 ? "rim" : v.place <= 30 ? "middle" : "between" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", c = "currentColor", out = [], x = v.half * v.place / 100, px = X0 + MM * x, k, r, y, d = "", s;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the drop, and four lines of equal oxygen; each line darkens what lies above it
      out.push('<path d="' + arc(v.half, ANGLE) + 'Z" fill="#7DB4DC" fill-opacity="0.16"/>');
      for (k = 1; k <= 5; k++) {
        s = 0.045 * v.air / 21 * 2;
        out.push('<path d="' + arc(v.half, ANGLE) + "Z" + arc(v.half, ANGLE * k / 5.001) + 'Z" fill="' + TEAL + '" fill-opacity="' + s.toFixed(3) + '" fill-rule="evenodd"/>');
        if (k < 5) out.push('<path d="' + arc(v.half, ANGLE * k / 5) + '" fill="none" stroke="currentColor" stroke-width="0.6" stroke-opacity="0.6"/>');
      }
      out.push('<path d="' + arc(v.half, ANGLE) + '" fill="none" stroke="#4E8DBD" stroke-width="1.6"/>');
      // the iron, with the electrons that go from the middle to the rims
      out.push('<rect x="14" y="' + Y0 + '" width="' + (W - 28) + '" height="40" fill="#8A9097" fill-opacity="0.45"/>', line(14, Y0, W - 14, Y0, c, 1.4));
      if (v.air > 0) [-1, 1].forEach(function (g) {
        var a = X0 + 14 * g, b = X0 + g * (MM * v.half * 0.9 - 8), e;
        out.push(line(a, Y0 + 24, b, Y0 + 24, TEAL, 1 + 1.2 * v.air / 21), head(b, Y0 + 24, g, 0, TEAL));
        e = (a + b) / 2;
        out.push('<circle cx="' + e.toFixed(1) + '" cy="' + (Y0 + 24) + '" r="6.5" fill="' + TEAL + '"/>', line(e - 3, Y0 + 24, e + 3, Y0 + 24, "var(--paper, #fff)", 1.4));
      });
      out.push(text("num", 22, Y0 + 15, vi ? "sắt" : "iron", "start"), text("lab", 18, 40, vi ? "không khí" : "air", "start"));
      // the place that the reader chose: the water above it
      r = v.half / Math.sin(ANGLE);
      y = Y0 - MM * (Math.sqrt(r * r - x * x) - r * Math.cos(ANGLE));
      out.push(line(px, y - 26, px, Y0 - 7, c, 1.4, ' stroke-dasharray="4 3"'), head(px, Y0 - 8, 0, 1, c));
      out.push('<circle cx="' + (px - 4).toFixed(1) + '" cy="' + (y - 32).toFixed(1) + '" r="5" fill="#C40000" stroke="currentColor" stroke-width="0.6"/>', '<circle cx="' + (px + 4).toFixed(1) + '" cy="' + (y - 32).toFixed(1) + '" r="5" fill="#C40000" stroke="currentColor" stroke-width="0.6"/>');
      // the oxygen that arrives at each place, in 1e-7 mol/(m2 s), on one scale for all drops
      [0, 20, 40, 60].forEach(function (q) {
        var h = AX - TALL * q / TOP;
        out.push(line(30, h, W - 14, h, c, q ? 0.3 : 1), text("num", 26, h + 3, q, "end"));
      });
      for (k = -120; k <= 120; k++) {
        s = v.half * k / 120.5; r = flow(v.half, s, v.air);
        if (r <= TOP) d += (d ? "L" : "M") + (X0 + MM * s).toFixed(1) + " " + (AX - TALL * r / TOP).toFixed(1);
      }
      if (d) out.push('<path d="' + d + '" fill="none" stroke="' + TEAL + '" stroke-width="2"/>');
      s = AX - TALL * Math.min(m.flow, TOP) / TOP;
      out.push(line(px, Y0 + 2, px, s, c, 0.8, ' stroke-dasharray="2 3"'), '<circle cx="' + px.toFixed(1) + '" cy="' + s.toFixed(1) + '" r="4.5" fill="' + TEAL + '"/>');
      if (m.flow > TOP) out.push(head(px, s - 6, 0, -1, TEAL));
      out.push(text("lab", px + (v.half > 6 && v.place > 60 ? -9 : 9), Math.max(s - 5, AX - TALL + 12), t.num(m.flow, 1), v.half > 6 && v.place > 60 ? "end" : "start"));
      out.push(text("num", 34, AX - TALL - 8, vi ? "oxygen đến mặt sắt" : "oxygen that reaches the iron", "start"));
      out.push(text("num", X0 - MM * v.half, AX + 13, vi ? "mép" : "rim"), text("num", X0, AX + 13, vi ? "giữa" : "middle"), text("num", X0 + MM * v.half, AX + 13, vi ? "mép" : "rim"));
      return out.join("");
    },
  };
})());

/* I1, chapter 5: three rings of oxygen atoms and five ions at one scale, from the top and from the side. See figure.yaml. */
chbFigure("ring-chooser", (function () {
  var W = 440, H = 290, K = 33, CX = 140, CY = 140, SX = 350, SY = 176;
  var WIDE = [1.36, 1.94, 2.66, 2.94, 3.34], NAME = ["Li", "Na", "K", "Rb", "Cs"], HEX = ["#CBD2DA", "#B190FE", "#975FA4", "#CBD2DA", "#CBD2DA"];
  var HOLE = { 4: [1.2, 1.5], 5: [1.7, 2.2], 6: [2.6, 3.2] }, OX = 27;
  function ball(x, y, r, style) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r.toFixed(1) + '" style="' + style + '"/>'; }
  function name(x, y, s) { return '<text class="lab" text-anchor="middle" x="' + x.toFixed(1) + '" y="' + (y + 4).toFixed(1) + '" style="fill:#1a1a1a">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = HOLE[v.ring], w = WIDE[v.ion];
      return { wide: w, low: h[0], high: h[1], say: w < h[0] ? "rattles" : w > h[1] ? "above" : "sits" };
    },
    draw: function (v, m) {
      var n = v.ring, mid = K * (m.low + m.high) / 4, r = K * m.wide / 2, far = mid + OX, i, a, b, c, d, pts, line = "";
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var shift = m.say === "rattles" ? mid - r : 0, ion = "fill:" + HEX[v.ion] + ";fill-opacity:" + (m.say === "above" ? 0.8 : 1) + ";stroke:#1a1a1a;stroke-width:1.2";
      function at(q, t) { return (CX + q * Math.sin(t)).toFixed(1) + " " + (CY - q * Math.cos(t)).toFixed(1); }
      for (i = 0; i < n; i++) {
        a = 2 * Math.PI * i / n; d = 2 * Math.PI / n; b = a + d * 0.34; c = a + d * 0.66;
        line += (i ? "L" : "M") + at(far, a) + "L" + at(far + 15, b) + "L" + at(far + 15, c);
      }
      out.push('<path d="' + line + 'Z" style="fill:none;stroke:var(--ink, #1a1a1a);stroke-width:4;stroke-linejoin:round"/>');
      for (i = 0; i < n; i++) { pts = at(far, 2 * Math.PI * i / n).split(" "); out.push(ball(+pts[0], +pts[1], OX * 0.62, "fill:#C30503;stroke:#1a1a1a;stroke-width:1")); }
      out.push(ball(CX, CY, K * m.high / 2, "fill:none;stroke:var(--ink, #1a1a1a);stroke-width:1;stroke-dasharray:3 3"), ball(CX, CY, K * m.low / 2, "fill:none;stroke:var(--ink, #1a1a1a);stroke-width:1;stroke-dasharray:3 3"));
      out.push(ball(CX + shift, CY, r, ion), name(CX + shift, CY, NAME[v.ion] + "⁺"));
      var up = m.say === "above" ? Math.sqrt(r * r - mid * mid) : 0;
      out.push('<line x1="' + (SX - far - 12) + '" x2="' + (SX + far + 12) + '" y1="' + SY + '" y2="' + SY + '" style="stroke:var(--ink, #1a1a1a);stroke-width:4;stroke-linecap:round"/>');
      out.push(ball(SX + shift * 0.7, SY - up, r, ion), name(SX + shift * 0.7, SY - up, NAME[v.ion] + "⁺"));
      out.push(ball(SX - far, SY, OX * 0.62, "fill:#C30503;stroke:#1a1a1a;stroke-width:1"), ball(SX + far, SY, OX * 0.62, "fill:#C30503;stroke:#1a1a1a;stroke-width:1"));
      return out.join("");
    }
  };
})());

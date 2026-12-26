/* I2, chapter 8: what the clouds of a ligand beside the bond do to the lower shelf and to the gap. See figure.yaml. */
chbFigure("three-kinds-of-ligands", (function () {
  var W = 480, H = 280, X = 330, Y = 205, K = 0.0062, OX = 78, LX = 176, CY = 128;  // K: pixels for one per centimetre
  var AIMS = "#7C3AED", BETWEEN = "#0F766E", LIGAND = "#1D4ED8", DONOR = "#C2410C";
  function lit(c) { return "fill:color-mix(in srgb, " + c + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (style || "") + '">' + s + "</text>"; }
  function line(a, b, c, d, style) { return '<line x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '" style="' + style + '"/>'; }
  function leaf(x, y, turn, r, fat, style) {
    return '<ellipse cx="' + (r / 2) + '" cy="0" rx="' + (r / 2) + '" ry="' + fat + '" transform="translate(' + x + " " + y + ") rotate(" + turn + ')" style="' + style + '"/>';
  }
  function mark(x, y, plus) { return '<path d="M' + (x - 5) + " " + y + "h10" + (plus ? "M" + x + " " + (y - 5) + "v10" : "") + '" stroke="#111827" stroke-width="2" fill="none"/>'; }
  function rise(x, a, b, hue) {
    var s = b < a ? 6 : -6;
    return line(x, a, x, b, "stroke:" + hue + ";stroke-width:2.4") + '<path d="M' + (x - 5) + " " + (b + s).toFixed(1) + "L" + x + " " + b.toFixed(1) + "L" + (x + 5) + " " + (b + s).toFixed(1) + '" style="fill:none;stroke:' + hue + ';stroke-width:2.4"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = 21600 - 4 * v.pi;
      return { gap: g, kj: Math.round(0.0119627 * g), say: v.pi > 0 ? "donor" : v.pi < 0 ? "acceptor" : "none" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], up = Y - K * 21600, low = Y - K * 4 * v.pi, k, a;
      var hue = v.pi > 0 ? DONOR : BETWEEN, size = 26 + 9 * Math.abs(v.pi) / 2200;
      // the picture: a clover leaf between the axes, and the p cloud of one ligand beside the bond
      out.push(line(OX, CY, LX, CY, "stroke:#8A94A3;stroke-width:1.2"));
      [[-45, 1], [45, 0], [135, 1], [225, 0]].forEach(function (q) { out.push(leaf(OX, CY, q[0], 62, 15, "fill:" + (q[1] ? "#6FB0A9" : "#E2F0EE") + ";stroke:" + BETWEEN + ";stroke-width:1.4")); });
      [[-1, -1, 0], [1, -1, 1], [-1, 1, 1], [1, 1, 0]].forEach(function (q) { out.push(mark(OX + 28 * q[0], CY + 28 * q[1], q[2])); });
      if (v.pi !== 0) {
        [[-90, 1], [90, 0]].forEach(function (q) {
          out.push(leaf(LX, CY, q[0], 1.5 * size, 0.42 * size, v.pi > 0 ? "fill:" + (q[1] ? "#EFA27E" : "#FBE9E1") + ";stroke:" + DONOR + ";stroke-width:1.6"
            : "fill:none;stroke:" + BETWEEN + ";stroke-width:1.6;stroke-dasharray:4 3"));
          out.push(mark(LX, Math.round(CY + (q[1] ? -0.85 : 0.85) * size), q[1]));
        });
      }
      out.push('<circle cx="' + OX + '" cy="' + CY + '" r="9" fill="#CBD5E1" stroke="#1F2937" stroke-width="1.2"/>', '<circle cx="' + LX + '" cy="' + CY + '" r="9" fill="#C3D1F6" stroke="' + LIGAND + '" stroke-width="1.4"/>');
      out.push(word(OX, 226, vi ? "kim loại" : "metal", "middle"), word(LX, 226, vi ? "phối tử" : "ligand", "middle"));
      out.push(word(LX, 46, v.pi > 0 ? (vi ? "đầy" : "full") : v.pi < 0 ? (vi ? "trống" : "empty") : (vi ? "không có" : "nothing"), "middle", lit(v.pi ? hue : "#64748B")));
      // the levels
      out.push(line(X - 76, Y, X + 76, Y, "stroke:#8A94A3;stroke-width:1.2;stroke-dasharray:4 4"));
      for (k = 0; k < 2; k += 1) { a = X - 42 + 44 * k; out.push(line(a, up, a + 38, up, "stroke:" + AIMS + ";stroke-width:3.5")); }
      for (k = 0; k < 3; k += 1) { a = X - 64 + 44 * k; out.push(line(a, low, a + 38, low, "stroke:" + BETWEEN + ";stroke-width:3.5")); }
      out.push(word(X + 52, up + 5, 'e<tspan dy="4" font-size="80%">g</tspan><tspan dy="-8">*</tspan>', "start", lit(AIMS)), word(X + 84, low + 5, 't<tspan dy="4" font-size="80%">2g</tspan>', "start", lit(BETWEEN)));
      if (Math.abs(v.pi) > 250) out.push(rise(X + 120, Y, low, hue));
      out.push(line(X - 90, up, X - 90, low, "stroke:var(--ink, #1a1a1a);stroke-width:1.4"));
      [[up, 6], [low, -6]].forEach(function (q) { out.push('<path d="M' + (X - 94) + " " + (q[0] + q[1]).toFixed(1) + "L" + (X - 90) + " " + q[0].toFixed(1) + "L" + (X - 86) + " " + (q[0] + q[1]).toFixed(1) + '" style="fill:none;stroke:var(--ink, #1a1a1a);stroke-width:1.4"/>'); });
      out.push(word(X, 30, (vi ? "độ tách " : "gap ") + t.num(m.gap, 0) + " cm⁻¹", "middle"));
      return out.join("");
    },
  };
})());

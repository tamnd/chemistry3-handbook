/* P9, chapter 9: two cones that touch, E = + and - of the root of (ax)^2 + (by)^2 with a = b = 50 kJ/mol for each angstrom, and a cut beside the tip; see figure.yaml. */
chbFigure("funnel-between-surfaces", (function () {
  var W = 480, H = 322, SLOPE = 50, UP = "#B45309", LOW = "#4B5563", TIP = "#15803D", SIDE = "#7C3AED", CX = 134, CY = 158, R = 104, HIGH = 108;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, hex, bold) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + side + '" style="' + (hex ? ink("fill", hex) : "") + (bold ? ";font-weight:700" : "") + '">' + s + "</text>"; }
  function path(points, style) { return '<path d="M' + points.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join(" L") + '" style="' + style + '"/>'; }
  /* a place on the page for a shape (x, y) and an energy e in units of the rim; the picture is seen from a little above */
  function place(x, y, e, turn) {
    var g = turn * Math.PI / 180;
    return [CX + R * (x * Math.cos(g) - y * Math.sin(g)), CY - HIGH * e - 0.26 * R * (x * Math.sin(g) + y * Math.cos(g))];
  }
  function cut(side, sign) {
    var end = Math.sqrt(1 - side * side), out = [], k, x;
    for (k = 0; k <= 40; k++) { x = end * (k / 20 - 1); out.push([x, side, sign * Math.sqrt(x * x + side * side)]); }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { gap: 2 * SLOPE * v.side, say: v.side === 0 ? "touch" : v.side <= 0.3 ? "near" : "far" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', hue = v.side === 0 ? TIP : SIDE;
      [[-1, LOW], [1, UP]].forEach(function (cone) {
        var s = cone[0], hex = cone[1], k, a, b, q, ring;
        for (k = 0; k < 24; k++) {
          a = k * Math.PI / 12;
          b = a + Math.PI / 12;
          out += path([place(0, 0, 0, v.turn), place(Math.cos(a), Math.sin(a), s, v.turn), place(Math.cos(b), Math.sin(b), s, v.turn)], "fill-opacity:0.13;stroke-width:0.5;stroke-opacity:0.55;" + ink("fill", hex) + ";" + ink("stroke", hex));
        }
        for (q = 1; q <= 3; q++) {
          ring = [];
          for (k = 0; k <= 48; k++) ring.push(place(q / 3 * Math.cos(k * Math.PI / 24), q / 3 * Math.sin(k * Math.PI / 24), s * q / 3, v.turn));
          out += path(ring, "fill:none;stroke-width:" + (q === 3 ? 1.4 : 0.6) + ";" + ink("stroke", hex));
        }
      });
      [-1, 1].forEach(function (s) { out += path(cut(v.side, s).map(function (p) { return place(p[0], p[1], p[2], v.turn); }), "fill:none;stroke-width:3.2;" + ink("stroke", hue)); });
      /* the same cut as a graph */
      function gx(x) { return 372 + 88 * x; }
      function gy(e) { return CY - 92 * e; }
      out += '<path class="axis" d="M278 50 V266 H466" fill="none"/>';
      [[-1, LOW], [1, UP]].forEach(function (c) { out += path(cut(v.side, c[0]).map(function (p) { return [gx(p[0]), gy(p[2])]; }), "fill:none;stroke-width:2.6;" + ink("stroke", c[1])); });
      if (v.side > 0) out += path([[gx(0), gy(v.side)], [gx(0), gy(-v.side)]], "fill:none;stroke-width:1.4;stroke-dasharray:4 3;" + ink("stroke", hue));
      out += word(278, 40, vi ? "năng lượng" : "energy", "middle") + word(372, 286, vi ? "hình dạng, dọc theo lát cắt" : "shape, along the cut", "middle") + word(CX, 313, vi ? "hai hướng thay đổi hình dạng" : "two ways to change the shape", "middle");
      return out + word(372, 22, v.side === 0 ? (vi ? "đi qua đỉnh" : "through the tip") : (vi ? "đi bên cạnh đỉnh" : "beside the tip"), "middle", hue, true);
    },
  };
})());

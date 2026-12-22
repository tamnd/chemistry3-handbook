/* P2, chapter 6: two hard balls meet. Left, the moment of the hit: the thin arrow is the flight of A against B, the
   thick one is its part along the line of centres. Right, the map of energy and angle with the area where they react.
   A drawing of a model, not a measurement; see figure.yaml. */
chbFigure("two-molecules-meet", (function () {
  var W = 400, H = 226, EA = 50, RAD = Math.PI / 180;
  var A = "#C06A12", B = "#4C7391", R = 30, AX = 52, AY = 86;               // the balls
  var X0 = 252, X1 = 388, Y0 = 184, Y1 = 28;                              // the map: 0 to 90 degrees, 0 to 100 kJ/mol

  function X(a) { return X0 + (X1 - X0) * a / 90; }
  function Y(e) { return Y0 - (Y0 - Y1) * e / 100; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"/>';
  }
  function ball(x, y, color, name, nx, ny) {
    var mix = "color-mix(in srgb, " + color + " 78%, var(--ink, #1a1a1a))";
    return '<circle fill="' + color + '" style="fill:' + mix + '" fill-opacity="0.35" stroke="' + color + '" cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '" r="' + R + '"/>' +
      text("lab", x + nx, y + ny, name);
  }
  function arrow(x, y, dx, dy, wide, accent) {                    // a line with a head, in the ink or in the accent
    var n = Math.sqrt(dx * dx + dy * dy), ux = dx / n, uy = dy / n, h = Math.min(4 + 1.8 * wide, n), w = h * 0.5;
    if (n < 2) return "";
    var bx = x + dx - h * ux, by = y + dy - h * uy, color = accent ? "var(--accent, #0f6868)" : "currentColor";
    return '<line stroke="currentColor" style="stroke:' + color + '" stroke-width="' + wide + '" x1="' + x.toFixed(2) + '" y1="' + y.toFixed(2) + '" x2="' + bx.toFixed(2) + '" y2="' + by.toFixed(2) + '"/>' +
      '<path fill="currentColor" style="fill:' + color + '" d="M' + (x + dx).toFixed(2) + "," + (y + dy).toFixed(2) + " L" + (bx - w * uy).toFixed(2) + "," + (by + w * ux).toFixed(2) +
      " L" + (bx + w * uy).toFixed(2) + "," + (by - w * ux).toFixed(2) + ' z"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = Math.cos(v.angle * RAD), along = v.e * c * c;
      return { along: along, ea: EA, say: along >= EA - 1e-9 ? "react" : v.e < EA ? "weak" : "glance" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", ok = m.say === "react", i, a;
      var nx = Math.cos(v.angle * RAD), ny = Math.sin(v.angle * RAD), bx = AX + 2 * R * nx, by = AY + 2 * R * ny;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');

      // the hit: A flies to the right, B is at rest
      out.push(ball(AX, AY, A, "A", -15 * ny, 15 * nx + 4), ball(bx, by, B, "B", -15 * ny, 15 * nx + 4));
      out.push(line("ref", AX - 44 * nx, AY - 44 * ny, AX + 104 * nx, AY + 104 * ny));
      var long = 98 * Math.sqrt(v.e / 80);
      out.push(arrow(AX, AY, long, 0, 1.3, false), arrow(AX, AY, long * nx * nx, long * nx * ny, 3.2, true));
      if (v.angle >= 15) {
        a = 46;
        out.push('<path class="ref" fill="none" d="M' + (AX + a) + "," + AY + " A" + a + "," + a + " 0 0 1 " + (AX + a * nx).toFixed(2) + "," + (AY + a * ny).toFixed(2) + '"/>');
        if (v.angle >= 30) out.push(text("lab", AX + 57 * Math.cos(v.angle * RAD / 2), AY + 57 * Math.sin(v.angle * RAD / 2) + 4, '<tspan class="it">θ</tspan>'));
      }
      out.push(text("lab", AX, 22, vi ? "A bay sang phải với" : "A flies to the right", "start"), text("lab", AX, 36, (vi ? "năng lượng " : "with ") + t.num(v.e, 0) + " kJ/mol", "start"));
      out.push(arrow(8, 197, 20, 0, 3.2, true), text("lab", 33, 201, vi ? "phần dọc đường nối tâm" : "the part along the line of centres", "start"));
      out.push(text("lab", 185, 150, ok ? (vi ? "phản ứng" : "they react") : vi ? "bật ra" : "they bounce"));

      // the map
      var edge = [];
      for (i = 0; i <= 45; i++) edge.push(X(i).toFixed(2) + "," + Y(EA / Math.pow(Math.cos(i * RAD), 2)).toFixed(2));
      out.push('<polygon class="fill-a" fill-opacity="0.2" points="' + edge.join(" ") + " " + X(0) + "," + Y(100) + '"/>');
      out.push('<polyline class="path" points="' + edge.join(" ") + '"/>');
      out.push(line("axis", X0, Y0, X1 + 4, Y0), line("axis", X0, Y0, X0, Y1 - 8));
      [0, 30, 60, 90].forEach(function (x) { out.push(line("tick", X(x), Y0, X(x), Y0 + 4), text("num", X(x), Y0 + 15, x + "°")); });
      [0, 50, 100].forEach(function (y) { out.push(line("tick", X0 - 4, Y(y), X0, Y(y)), text("num", X0 - 7, Y(y) + 3.5, y, "end")); });
      out.push(text("lab", X0 + 6, Y1 - 8, '<tspan class="it">E</tspan> (kJ/mol)', "start"), text("lab", X1 + 4, Y0 + 31, '<tspan class="it">θ</tspan>', "end"));
      out.push(text("lab", X(4), Y(88), vi ? "phản ứng" : "react", "start"), text("lab", X(66), Y(92), vi ? "bật ra" : "bounce"));
      out.push(line("ref", X(v.angle), Y0, X(v.angle), Y(v.e)), line("ref", X0, Y(v.e), X(v.angle), Y(v.e)));
      out.push('<circle class="' + (ok ? "dot-a" : "dot") + '" cx="' + t.f2(X(v.angle)) + '" cy="' + t.f2(Y(v.e)) + '" r="4.5"/>');
      return out.join("");
    },
  };
})());

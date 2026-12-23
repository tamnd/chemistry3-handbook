/* F1, chapter 10: an arrow of the length 1 at an angle, and its two shadows, in the circle and as two curves. The colours are those of
   the chapter (figs/F1/_f1_10.py), mixed with the ink of the page. */
chbFigure("arrow-and-shadows", (function () {
  var W = 400, H = 214, FIRST = "#2F6690", SECOND = "#B3471B", CX = 88, CY = 96, R = 70, X0 = 206, X1 = 386, RAD = Math.PI / 180;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function seg(c, x1, y1, x2, y2, style) {
    return '<line class="' + c + '" x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (style ? ' style="' + style + '"' : "") + "/>";
  }
  function line(points, hex, width, dash) {
    return '<polyline fill="none" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="5 4"' : "") + ' style="' + ink("stroke", hex) + '" points="' + points.join(" ") + '"/>';
  }
  function dot(x, y, r, hex) { return '<circle cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '" r="' + r + '" style="' + ink("fill", hex) + '"/>'; }

  function X(a) { return X0 + (X1 - X0) * a / 360; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = Math.cos(v.a * RAD), s = Math.sin(v.a * RAD), twin = (360 - v.a) % 360;
      return { level: c, upright: s, twin: twin, say: twin === v.a % 360 ? "one" : v.a % 180 === 90 ? "zero" : "pair" };
    },
    draw: function (v, m, t) {
      var out = [], a, cos = [], sin = [], x = CX + R * m.level, y = CY - R * m.upright, h, left, right;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<circle class="ref" fill="none" cx="' + CX + '" cy="' + CY + '" r="' + R + '"/>');
      out.push(seg("axis", CX - R - 12, CY, CX + R + 12, CY), seg("axis", CX, CY + R + 12, CX, CY - R - 12));
      out.push(seg("ref", x, y, x, CY), seg("ref", x, y, CX, y));
      // the two shadows, and then the arrow with its head
      out.push('<g stroke-width="4">', seg("", CX, CY, x, CY, ink("stroke", FIRST)), seg("", CX, CY, CX, y, ink("stroke", SECOND)), "</g>");
      out.push('<line x1="' + CX + '" y1="' + CY + '" x2="' + t.f2(x) + '" y2="' + t.f2(y) + '" stroke-width="2" style="stroke:var(--ink, #1a1a1a)"/>');
      h = v.a * RAD;
      left = [x - 9 * Math.cos(h - 0.4), y + 9 * Math.sin(h - 0.4)];
      right = [x - 9 * Math.cos(h + 0.4), y + 9 * Math.sin(h + 0.4)];
      out.push('<polygon style="fill:var(--ink, #1a1a1a)" points="' + [[x, y], left, right].map(function (p) { return t.f2(p[0]) + "," + t.f2(p[1]); }).join(" ") + '"/>');
      // the curves against the angle
      out.push(seg("axis", X0, CY, X1 + 6, CY), seg("axis", X0, CY + R + 8, X0, CY - R - 8));
      for (a = 0; a <= 360; a += 4) {
        cos.push(t.f2(X(a)) + "," + t.f2(CY - R * Math.cos(a * RAD)));
        sin.push(t.f2(X(a)) + "," + t.f2(CY - R * Math.sin(a * RAD)));
      }
      out.push(line(cos, FIRST, 1.6), line(sin, SECOND, 1.4, true));
      out.push(seg("ref", X(v.a), CY - R, X(v.a), CY + R));
      out.push(dot(X(v.a), CY - R * m.level, 4, FIRST), dot(X(v.a), CY - R * m.upright, 4, SECOND));
      [90, 180, 270, 360].forEach(function (k) {
        out.push(seg("tick", X(k), CY + R + 8, X(k), CY + R + 12), text("num", X(k), CY + R + 25, k + "°"));
      });
      out.push(seg("ref", X0, CY + R + 8, X1, CY + R + 8), text("num", X0 - 5, CY - R + 4, "1", "end"), text("num", X0 - 5, CY + R + 4, "−1", "end"));
      out.push(text("lab", X1 + 6, 209, t.lang === "vi" ? "nét liền: bóng thứ nhất; nét đứt: bóng thứ hai" : "solid: first shadow; dashed: second shadow", "end"));
      return out.join("");
    }
  };
})());

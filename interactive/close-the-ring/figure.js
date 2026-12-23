/* Q1, chapter 2: a wave on a ring closes only when a whole number of waves fits; see figure.yaml. */
chbFigure("close-the-ring", (function () {
  var W = 460, H = 270, CX = 230, CY = 135, R = 84, UP = 28;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var gap = 1 - Math.cos(2 * Math.PI * v.waves), whole = Math.abs(v.waves - Math.round(v.waves)) < 0.01;
      return { gap: whole ? 0 : gap, say: whole ? (v.waves < 0.01 ? "flat" : "closed") : "open" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, u, pts = "", yb = CY - R - UP, ye = CY - R - UP * (1 - m.gap);
      out += '<circle fill="none" class="grid" cx="' + CX + '" cy="' + CY + '" r="' + R + '"/>';
      for (i = 0; i <= 720; i++) {
        u = 2 * Math.PI * i / 720;                                // the way around, clockwise from the top
        pts += (i ? "L" : "M") + t.f2(CX + (R + UP * Math.cos(v.waves * u)) * Math.sin(u)) + " " + t.f2(CY - (R + UP * Math.cos(v.waves * u)) * Math.cos(u));
      }
      out += '<path fill="none" stroke-width="2.4" ' + ink("stroke", "#1D4ED8") + ' d="' + pts + '"/>';
      if (m.gap > 0) out += line("", CX, yb, CX, ye, ' stroke-width="2" stroke-dasharray="3 3" ' + ink("stroke", "#B45309"));
      out += '<circle r="4.5" ' + ink("fill", "#B45309") + ' cx="' + CX + '" cy="' + t.f2(yb) + '"/><circle r="4.5" ' + ink("fill", "#B45309") + ' cx="' + CX + '" cy="' + t.f2(ye) + '"/>';
      out += line("tick", CX + 8, yb - 3, CX + 118, yb - 3) + text("num", CX + 122, yb + 1, vi ? "điểm đầu" : "beginning", "start");
      if (m.gap > 0.25) out += line("tick", CX - 8, ye, CX - 128, 24) + text("num", CX - 132, 24, vi ? "điểm cuối" : "end", "end");
      return out;
    },
  };
})());

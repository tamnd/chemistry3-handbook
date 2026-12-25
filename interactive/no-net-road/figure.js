/* B2, chapter 8: acetyl groups turn the circle and add no helper; see figure.yaml. */
chbFigure("no-net-road", (function () {
  var W = 460, H = 262, GREEN = "#0F6868", BROWN = "#A16207", GREY = "#6B7280", CX = 226, CY = 97, R = 74;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, s, anchor) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function axis(x1, y1, x2, y2) { return '<line class="axis" x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '"/>'; }
  function line(x1, y1, x2, y2, hex, w, dash) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + " " + ink("stroke", hex) + "/>";
  }
  function box(x, y, w, h, hex, o) {
    return '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(Math.max(h, 0)) + '" fill="' + hex + '" fill-opacity="' + o + '" stroke-width="1.3" ' + ink("stroke", hex) + "/>";
  }
  function dot(x, y, r, hex) { return '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + r + '" ' + ink("fill", hex) + "/>"; }
  function beads(x, y, n, hex, r, d) {
    var s = n > 1 ? line(x, y, x + (n - 1) * d, y, hex, 1.4) : "", i;
    for (i = 0; i < n; i++) s += dot(x + i * d, y, r, hex);
    return s;
  }
  function arrow(x1, y, x2, w, hex) {
    var d = x2 > x1 ? 1 : -1, s = 4 + w;
    return line(x1, y, x2 - d * s, y, hex, w.toFixed(1)) + '<path d="M ' + f1(x2) + " " + f1(y) + " L " + f1(x2 - d * s * 1.5) + " " + f1(y - s * 0.8) + " L " + f1(x2 - d * s * 1.5) + " " + f1(y + s * 0.8) + ' Z" ' + ink("fill", hex) + "/>";
  }
  function arc(a, b) {
    var q = Math.PI / 180, x1 = CX + R * Math.cos(a * q), y1 = CY + R * Math.sin(a * q), x2 = CX + R * Math.cos(b * q), y2 = CY + R * Math.sin(b * q), c = (b + 14) * q, d = b * q;
    return '<path d="M ' + f1(x1) + " " + f1(y1) + " A " + R + " " + R + " 0 0 1 " + f1(x2) + " " + f1(y2) + '" fill="none" stroke-width="3" ' + ink("stroke", GREEN) + "/>"
      + '<path d="M ' + f1(CX + R * Math.cos(c)) + " " + f1(CY + R * Math.sin(c)) + " L " + f1(CX + (R - 6) * Math.cos(d)) + " " + f1(CY + (R - 6) * Math.sin(d)) + " L " + f1(CX + (R + 6) * Math.cos(d)) + " " + f1(CY + (R + 6) * Math.sin(d)) + ' Z" ' + ink("fill", GREEN) + "/>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = Math.min(v.g, Math.floor((6 + v.f) / 2)), h = 6 + v.f - 2 * u;
      return { h: h, c: h ? 2 * v.t : 0, b: 0, u: u, say: h === 0 ? "stop" : u < v.g ? "short" : v.g ? "sugar" : v.f ? "fill" : v.t ? "turn" : "start" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x, y;
      out += text(14, 18, vi ? "nhóm acetyl đã đến" : "acetyl groups that came", "start");
      for (k = 0; k < v.t; k++) out += beads(20 + 27 * (k % 4), 36 + 17 * Math.floor(k / 4), 2, GREEN, 4.2, 11);
      out += text(446, 18, vi ? "CO\u2082 từ chúng" : "CO\u2082 from them", "end");
      for (k = 0; k < m.c; k++) out += dot(336 + 15 * (k % 8), 36 + 17 * Math.floor(k / 8), 4.2, GREY);
      if (m.h) out += arc(-80, -14) + arc(10, 76) + arc(100, 166) + arc(190, 256);
      else out += '<circle cx="' + CX + '" cy="' + CY + '" r="' + R + '" fill="none" stroke-width="2" stroke-dasharray="4 5" ' + ink("stroke", GREY) + "/>";
      for (k = 0; k < m.h; k++) {
        x = CX - 39 + 26 * (k % 4) - 4.5; y = CY - 32 + 25 * Math.floor(k / 4) - 4.5;
        out += dot(x, y, 4.2, BROWN) + dot(x + 9, y, 4.2, BROWN) + dot(x, y + 9, 4.2, BROWN) + dot(x + 9, y + 9, 4.2, BROWN);
      }
      out += text(CX, CY + 46, (vi ? "chất giúp việc: " : "helpers: ") + m.h);
      out += text(14, 190, vi ? "pyruvate lấp đầy chu trình" : "pyruvate, in by filling", "start");
      for (k = 0; k < v.f; k++) out += beads(20 + 44 * (k % 4), 208 + 17 * Math.floor(k / 4), 3, BROWN, 4.2, 11);
      out += text(446, 190, vi ? "glucose làm ra" : "glucose made", "end");
      for (k = 0; k < m.u; k++) out += beads(306 + 79 * (k % 2), 208 + 17 * Math.floor(k / 2), 6, BROWN, 4.2, 11);
      if (v.f) out += arrow(148, 176, 172, 2, BROWN);
      if (m.u) out += arrow(280, 176, 304, 2, BROWN);
      return out;
    },
  };
})());

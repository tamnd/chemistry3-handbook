/* P4, chapter 7: one meeting, its energy and its aim against a threshold of 50 kJ/mol; see figure.yaml. The part along the line of the
   centres is purple and the good spot is amber, as in figs/P4/p4-07-aim-and-energy.py. */
chbFigure("aim-and-energy", (function () {

  var W = 460, H = 240, GATE = 50, R0 = 25, QX = 118, QY = 122;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function stroke(x1, y1, x2, y2, hex, w, extra) { return line("", x1, y1, x2, y2, ' stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "")); }
  function disc(x, y, r, hex, k, dash) {
    return '<circle r="' + r.toFixed(2) + '" cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '" fill="' + hex + '" fill-opacity="' + k + '" stroke="' + hex + '" stroke-width="1.2"' + (dash ? ' stroke-dasharray="4 3"' : "") + "/>";
  }
  function arrow(x1, y1, x2, y2, hex, w) {
    var a = Math.atan2(y2 - y1, x2 - x1), p = [0.42, -0.42].map(function (s) { return (x2 - 7 * Math.cos(a + s)).toFixed(2) + "," + (y2 - 7 * Math.sin(a + s)).toFixed(2); });
    if (Math.hypot(x2 - x1, y2 - y1) < 3) return "";
    return stroke(x1, y1, x2 - 5 * Math.cos(a), y2 - 5 * Math.sin(a), hex, w) + '<polygon ' + ink("fill", hex) + ' points="' + x2.toFixed(2) + "," + y2.toFixed(2) + " " + p.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var hit = v.b <= 1, part = hit ? v.e * (1 - v.b * v.b) : 0, spot = v.e > GATE ? Math.sqrt(1 - GATE / v.e) : 0;
      return { part: part, spot: spot, disc: 100 * spot * spot, say: !hit ? "miss" : v.e < GATE ? "never" : part >= GATE ? "good" : "side" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", hit = v.b <= 1, c = Math.sqrt(Math.max(0, 1 - v.b * v.b)), px = QX - 2 * R0 * c, py = QY - 2 * R0 * v.b, k = 128 / 200, base = 196;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", 88, 18, vi ? "cuộc gặp" : "the meeting"), text("lab", 236, 18, vi ? "tấm bia, nhìn dọc đường đi" : "target, seen along the way"), text("lab", 388, 18, vi ? "năng lượng (kJ/mol)" : "energy (kJ/mol)"));
      out.push(disc(QX, QY, R0, "#64748B", 0.4), disc(px, py, R0, "#1D4ED8", 0.4), disc(QX, QY, 1.6, "#64748B", 1), disc(px, py, 1.6, "#1D4ED8", 1));
      if (hit) {
        out.push(line("ref", px - 38 * c, py - 38 * v.b, QX + 38 * c, QY + 38 * v.b));
        out.push(arrow(px - 50, py, px, py, "#334155", 1.7), arrow(px - 50 * c * c, py - 50 * c * v.b, px, py, "#86198F", 2.2));
      } else {
        out.push(arrow(px - 50, py, px + 60, py, "#334155", 1.7));
      }
      out.push(disc(236, QY, 54, "#334155", 0.1), m.spot > 0 ? disc(236, QY, 54 * m.spot, "#B45309", 0.35) : "", disc(236, QY - 54 * v.b, 3.4, "#1D4ED8", 1));
      out.push(text("num", 236, 212, m.spot > 0 ? (vi ? "vết tốt: đến " : "good spot: up to ") + t.num(m.spot, 2) + " d" : (vi ? "không có vết tốt" : "no good spot"), "middle"));
      [[352, v.e, "#334155", vi ? "tất cả" : "all"], [412, m.part, "#86198F", vi ? "dọc đường nối tâm" : "along the line"]].forEach(function (b) {
        out.push('<rect x="' + (b[0] - 14) + '" y="' + (base - k * b[1]).toFixed(2) + '" width="28" height="' + (k * b[1]).toFixed(2) + '" fill="' + b[2] + '" fill-opacity="0.45" stroke="' + b[2] + '"/>');
        out.push(text("num", b[0], base - k * (b[1] > 38 && b[1] < 50 ? 50 : b[1]) - 5, t.num(b[1], 0)), text("num", b[0], base + 15, b[3]));
      });
      out.push(line("axis", 330, base, 444, base), stroke(330, base - k * GATE, 444, base - k * GATE, "#BE123C", 1.3, ' stroke-dasharray="4 3"'), text("num", 328, base - k * GATE + 4, "50", "end"));
      return out.join("");
    },
  };
})());

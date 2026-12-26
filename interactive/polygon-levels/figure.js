/* O2, chapter 9: the circle with a polygon, one corner down, gives the levels 2 cos(2 pi j/n), and the reader puts in electrons. See figure.yaml. */
chbFigure("polygon-levels", (function () {

  var W = 460, H = 262, CX = 88, MID = 116, UNIT = 36, X0 = 244, BASE = 206, HIGH = 17, BLUE = "#6D28D9", TEAL = "#0F6868", BROWN = "#B45309", GREY = "#6B7280";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function bar(x1, y1, x2, y2, hex, w, extra) { return line("", x1, y1, x2, y2, ' stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "")); }
  function spin(x, y, d) {                                                // one electron, up (-1) or down (1)
    return bar(x, y + 9, x, y - 9, BROWN, 1.4) + bar(x, y + 9 * d, x - 3, y + 4 * d, BROWN, 1.4) + bar(x, y + 9 * d, x + 3, y + 4 * d, BROWN, 1.4);
  }
  // The levels from the lowest up, equal ones together: [{x, of, put}]. A group takes one electron for each level before the first pair.
  function shelves(n, electrons) {
    var out = [], left = electrons, j;
    for (j = 0; j <= Math.floor(n / 2); j++) out.push({ x: 2 * Math.cos(2 * Math.PI * j / n), of: j === 0 || 2 * j === n ? 1 : 2 });
    out.forEach(function (g) { if (Math.abs(g.x) < 1e-12) g.x = 0; g.put = Math.min(left, 2 * g.of); left -= g.put; });
    return out;
  }
  function pairs(n, e) {                                                  // n/2 double bonds, and for an odd ring one p orbital more
    var h = 2 * Math.floor(n / 2);
    return Math.min(e, h) - Math.max(0, e - h - 2 * (n % 2)) + 0;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.n), e = Math.round(v.e), put = Math.min(e, 2 * n), gs = shelves(n, put), sum = 0, single = 0, high = false, room = false;
      gs.forEach(function (g) { sum += g.x * g.put; single += g.put <= g.of ? g.put : 2 * g.of - g.put; if (g.put && g.x < -1e-9) high = true; if (!g.put && g.x > 1e-9) room = true; });
      return { ring: put === 2 * n ? 0 : sum + 0, pairs: pairs(n, put),
        say: e === 0 ? "none" : e > 2 * n ? "over" : e === 2 * n ? "brim" : single === 2 ? "pair" : single === 1 ? "one" : high ? "high" : room ? "room" : "closed" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", n = Math.round(v.n), put = Math.min(Math.round(v.e), 2 * n), p = [], j;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(line("grid", 6, MID, 316, MID, ' stroke-dasharray="5 4"'), text("num", 332, MID - 6, "α", "start"));
      for (j = 0; j < n; j++) p.push([CX + 2 * UNIT * Math.sin(2 * Math.PI * j / n), MID + 2 * UNIT * Math.cos(2 * Math.PI * j / n)]);
      out.push('<circle fill="none" stroke-width="1.2" ' + ink("stroke", GREY) + ' cx="' + CX + '" cy="' + MID + '" r="' + 2 * UNIT + '"/>');
      out.push('<polygon fill="' + BLUE + '" fill-opacity="0.08" stroke-width="2" ' + ink("stroke", BLUE) + ' points="' + p.map(function (q) { return t.f2(q[0]) + "," + t.f2(q[1]); }).join(" ") + '"/>');
      p.forEach(function (q) { out.push('<circle r="4.5" ' + ink("fill", BLUE) + ' cx="' + t.f2(q[0]) + '" cy="' + t.f2(q[1]) + '"/>'); });
      shelves(n, put).forEach(function (g, j) {                            // a larger x is drawn lower, because beta is negative
        var y = MID + UNIT * g.x, i, cx, first = X0 - (g.of * 44 - 8) / 2;
        out.push(line("", p[j][0] + 6, y, first - 4, y, ' stroke-width="0.9" stroke-dasharray="1.5 3" ' + ink("stroke", BLUE)));
        for (i = 0; i < g.of; i++) {
          cx = first + i * 44 + 18;
          out.push(bar(cx - 18, y, cx + 18, y, g.put ? "#111827" : GREY, g.put ? 2.6 : 1.6));
          if (g.put > i) out.push(spin(cx - (g.put > g.of + i ? 4 : 0), y, -1));
          if (g.put > g.of + i) out.push(spin(cx + 4, y, 1));
        }
        out.push(text("num", 296, y + (g.x === 0 ? 14 : 4), t.num(g.x, Math.abs(g.x - Math.round(g.x)) < 1e-9 ? 0 : 2), "start"));
      });
      out.push(text("lab", CX, 226, vi ? "các đỉnh" : "corners"), text("lab", X0, 226, vi ? "các mức" : "levels"));
      [["ring", 372, TEAL, vi ? "vòng" : "the ring"], ["pairs", 424, GREY, vi ? "riêng rẽ" : "separate"]].forEach(function (b) {
        var h = HIGH * m[b[0]];
        out.push('<rect x="' + (b[1] - 18) + '" y="' + t.f2(BASE - Math.max(h, 0)) + '" width="36" height="' + t.f2(Math.abs(h)) + '" fill-opacity="0.35" stroke-width="1.4" ' + 'fill="' + b[2] + '" ' + ink("stroke", b[2]) + "/>");
        out.push(text("lab", b[1], BASE - Math.max(h, 0) - 6, t.num(m[b[0]], Math.abs(m[b[0]] - Math.round(m[b[0]])) < 1e-9 ? 0 : 2)), text("lab", b[1], 226, b[3]));
      });
      out.push(line("axis", 346, BASE, 450, BASE), text("num", 398, 246, vi ? "năng lượng, tính theo β" : "energy, in units of β"));
      return out.join("");
    },
  };
})());

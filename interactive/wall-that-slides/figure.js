/* P6, chapter 1: a sliding wall between two gases and the number of ways for each of its places; see figure.yaml. The spread is the
   standard deviation of the place when each way has the same chance. The colours are those of the volume (figs/P6/_p6.py). */
chbFigure("wall-that-slides", (function () {
  var W = 400, H = 232, LEFT = 40, WIDE = 330, TOP = 84, FOOT = 188, MANY = "#B45309", WAY = "#1D4ED8", ALL = [0, 40, 400, 4000];
  function css(kind, hex, part) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " " + part + '%, var(--paper, #ffffff))"'; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function X(p) { return LEFT + WIDE * p; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = ALL[v.size], a = n * v.part / 100, b = n - a;
      return { left: a, right: b, best: a / n, spread: Math.sqrt((a + 1) * (b + 1) / (n + 3)) / (n + 2), say: ["", "few", "some", "many"][v.size] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], line = [], i, x, y, p, wall = X(m.best), shown = Math.round(0.4 * v.part);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i < 40; i++) {
        p = (i < shown ? i + 0.5 : i - shown + 0.5) * 0.75488 % 1;
        x = i < shown ? LEFT + 7 + (wall - LEFT - 16) * p : wall + 9 + (LEFT + WIDE - wall - 16) * p;
        y = 27 + 33 * ((i * 0.56984 + 0.2) % 1);
        out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="3" ' + ink("fill", WAY) + "/>");
      }
      out.push('<rect class="axis" fill="none" style="fill:none" x="' + LEFT + '" y="20" width="' + WIDE + '" height="46"/>');
      out.push('<line x1="' + t.f2(wall) + '" x2="' + t.f2(wall) + '" y1="20" y2="66" stroke-width="4" ' + ink("stroke", "#4B5563") + "/>");
      out.push('<line class="ref" x1="' + t.f2(wall) + '" x2="' + t.f2(wall) + '" y1="66" y2="' + FOOT + '"/>');
      for (i = 0; i <= 660; i++) {
        p = i / 660;
        y = p > 0 && p < 1 ? Math.exp(m.left * Math.log(p / m.best) + m.right * Math.log((1 - p) / (1 - m.best))) : 0;
        line.push(t.f2(X(p)) + "," + t.f2(FOOT - (FOOT - TOP) * y));
      }
      out.push('<polygon points="' + X(0) + "," + FOOT + " " + line.join(" ") + " " + X(1) + "," + FOOT + '" ' + css("fill", MANY, 20) + "/>");
      out.push('<polyline fill="none" stroke-width="1.5" ' + ink("stroke", MANY) + ' points="' + line.join(" ") + '"/>');
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + (LEFT + WIDE + 8) + '" y2="' + FOOT + '"/>');
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + LEFT + '" y2="' + (TOP - 6) + '"/>');
      out.push(text("num", LEFT - 5, TOP + 4, "1", "end")); out.push(text("num", LEFT - 5, FOOT + 3, "0", "end"));
      [0, 0.25, 0.5, 0.75, 1].forEach(function (q) { out.push(text("num", X(q), FOOT + 15, t.num(q, q * 2 % 1 ? 2 : q % 1 ? 1 : 0))); });
      out.push(text("lab", X(0.5), FOOT + 34, vi ? "vị trí của vách" : "place of the wall"));
      out.push(text("lab", LEFT + 6, TOP + 4, vi ? "số cách" : "ways", "start"));
      out.push(text("lab", (LEFT + wall) / 2, 14, m.left)); out.push(text("lab", (wall + LEFT + WIDE) / 2, 14, m.right));
      return out.join("");
    }
  };
})());

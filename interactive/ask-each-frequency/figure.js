/* F5, chapter 7: eight readings, a wave to ask with, and the eight products; see figure.yaml. */
chbFigure("ask-each-frequency", (function () {
  var W = 460, H = 256, X0 = 92, DX = 40, R = Math.SQRT1_2 / 2, READ = [1.5, R, 0, -R, -1.5, -R, 0, R];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dot(x, y, r, hex) { return '<circle r="' + r + '" ' + ink("fill", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"/>'; }
  function curve(hex, wide, d, extra) { return '<path fill="none" stroke-width="' + wide + '" ' + ink("stroke", hex) + (extra || "") + ' d="' + d + '"/>'; }
  function ask(q, n) { return Math.cos(2 * Math.PI * q * n / 8); }
  function px(n) { return X0 + DX * n; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sum = 0, n, whole = Math.abs(v.turns - Math.round(v.turns)) < 1e-6;
      for (n = 0; n < 8; n++) sum += READ[n] * ask(v.turns, n);
      if (Math.abs(sum) < 1e-12) sum = 0;
      return { total: sum, say: !whole ? "between" : Math.abs(sum) > 1e-6 ? "there" : "missing" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d = "", n, y;
      var rows = [[50, vi ? "số đo" : "readings"], [128, vi ? "câu hỏi" : "question"], [206, vi ? "tích" : "products"]], tall = 24;
      rows.forEach(function (r) { out += line("grid", px(0) - 10, r[0], px(7) + 10, r[0]) + text("num", px(0) - 18, r[0] + 4, r[1], "end"); });
      for (n = 0; n <= 7.001; n += 0.05) d += (n ? "L" : "M") + t.f2(px(n)) + " " + t.f2(rows[1][0] - tall * ask(v.turns, n));
      out += curve("#1D4ED8", 1.2, d);
      for (n = 0; n < 8; n++) {
        y = READ[n];
        out += line("", px(n), rows[0][0], px(n), rows[0][0] - tall * y, " stroke-width=\"1.4\" " + ink("stroke", "#1F2328")) + dot(px(n), rows[0][0] - tall * y, 3.6, "#1F2328");
        out += dot(px(n), rows[1][0] - tall * ask(v.turns, n), 3.6, "#1D4ED8");
        y *= ask(v.turns, n);
        out += line("", px(n), rows[2][0], px(n), rows[2][0] - tall * y, " stroke-width=\"9\" " + ink("stroke", y < 0 ? "#B45309" : "#0F766E"));
        out += text("num", px(n), 251, t.num(n, 0));
      }
      return out + text("lab", 420, 188, vi ? "tổng" : "sum") + text("lab", 420, 210, t.num(m.total, 2));
    },
  };
})());

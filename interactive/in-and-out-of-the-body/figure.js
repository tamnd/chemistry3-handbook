/* P10, chapter 14: a body that takes in one unit a day for 400 days and gives it back with one half-life; see figure.yaml. Still picture: figs/P10/p10-14-amounts.py. */
chbFigure("in-and-out-of-the-body", (function () {
  var W = 420, H = 270, X0 = 48, X1 = 404, Y0 = 222, Y1 = 34, FILL = "#B45309", GREY = "#6B7280";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, a) { return "<line " + a + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function px(d) { return X0 + d / 800 * (X1 - X0); }
  function py(q) { return Y0 - q / 220 * (Y0 - Y1); }
  function now(half, d) {
    var k = Math.LN2 / half;
    return d <= 400 ? (1 - Math.exp(-k * d)) / k : (1 - Math.exp(-k * 400)) / k * Math.exp(-k * (d - 400));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var level = v.half / Math.LN2, q = now(v.half, v.day);
      return { level: level, now: q, share: 100 * q / level, say: v.day > 400 ? "out" : q > 0.9 * level ? "level" : "fill" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d = "";
      for (k = 0; k <= 200; k += 50) out.push(line(X0 - 4, py(k), X0, py(k), 'class="axis"'), text("num", X0 - 8, py(k) + 4, String(k), "end"));
      for (k = 0; k <= 800; k += 200) out.push(line(px(k), Y0, px(k), Y0 + 4, 'class="axis"'), text("num", px(k), Y0 + 17, String(k)));
      for (k = 0; k <= 160; k += 1) d += (k ? "L" : "M") + px(5 * k).toFixed(1) + " " + py(now(v.half, 5 * k)).toFixed(1);
      out.push('<path stroke="none" fill-opacity="0.18" ' + ink("fill", FILL) + ' d="' + d + "L" + X1 + " " + Y0 + "L" + X0 + " " + Y0 + 'Z"/>');
      out.push('<path fill="none" stroke-width="2.4" ' + ink("stroke", FILL) + ' d="' + d + '"/>');
      out.push(line(X0, py(m.level), X1, py(m.level), 'stroke-dasharray="5 4" ' + ink("stroke", GREY)));
      out.push(line(X0, Y0, X0, Y1 - 10, 'class="axis"'), line(X0, Y0, X1, Y0, 'class="axis"'));
      out.push(text("lab", X1, py(m.level) - 6, vi ? "mức" : "level", "end"));
      out.push(text("lab", 8, 14, vi ? "đơn vị trong cơ thể" : "units in the body", "start"), text("lab", (X0 + X1) / 2, 260, vi ? "ngày" : "days"));
      out.push('<circle r="5" ' + ink("fill", FILL) + ' cx="' + px(v.day).toFixed(1) + '" cy="' + py(m.now).toFixed(1) + '"/>');
      return out.join("");
    },
  };
})());

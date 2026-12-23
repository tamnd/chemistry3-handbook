/* F5, chapter 7: the mirror walks and the record grows; see figure.yaml. */
chbFigure("walk-the-mirror", (function () {
  var W = 460, H = 250, X0 = 24, X1 = 436, YM = 160, TALL = 56, LAMPS = [[[1000, 1]], [[1000, 1], [1100, 1]], []], k;
  for (k = 0; k <= 60; k++) LAMPS[2].push([500 + 50 * k, Math.exp(-Math.pow((50 * k - 1000) / 600, 2) / 2)]);
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dot(x, y, r, hex) { return '<circle r="' + r + '" ' + ink("fill", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"/>'; }
  function curve(hex, wide, d, extra) { return '<path fill="none" stroke-width="' + wide + '" ' + ink("stroke", hex) + (extra || "") + ' d="' + d + '"/>'; }
  function record(lamp, path) {                                                                                     // path in micrometres
    var top = 0, sum = 0;
    LAMPS[lamp - 1].forEach(function (c) { top += c[1]; sum += c[1] * Math.cos(2 * Math.PI * c[0] * path * 1e-4); });
    return sum / top;
  }
  function px(path) { return X0 + (X1 - X0) * (path + 60) / 120; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = record(v.lamp, 2 * v.mirror);
      return { path: 2 * v.mirror, swing: Math.abs(s) < 1e-12 ? 0 : s, say: v.mirror === 0 ? "middle" : ["one", "two", "many"][v.lamp - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d = "", x, at = px(m.path), blue = "#1D4ED8";
      out += line("grid", X0, 40, X1, 40) + line("", px(0), 32, px(0), 48, " stroke-width=\"1.2\" " + ink("stroke", "#6B7280"));
      out += line("", at, 22, at, 58, ' stroke-linecap="round" stroke-width="5" ' + ink("stroke", blue));                 // the mirror, drawn on the scale of its path difference
      out += text("num", X0, 16, vi ? "gương" : "mirror", "start") + text("num", px(0), 72, vi ? "hai đường bằng nhau" : "equal ways");
      out += line("grid", X0, YM, X1, YM);
      for (x = -60; x < m.path; x += 0.25) d += (d ? "L" : "M") + t.f2(px(x)) + " " + t.f2(YM - TALL * record(v.lamp, x));
      d += (d ? "L" : "M") + t.f2(at) + " " + t.f2(YM - TALL * m.swing);
      out += curve("#1F2328", 1.4, d) + dot(at, YM - TALL * m.swing, 5, blue);
      out += line("axis", X0, 222, X1, 222);
      for (x = -60; x <= 60; x += 30) out += line("tick", px(x), 222, px(x), 226) + text("num", px(x), 239, t.num(x, 0));
      return out + text("num", X1, 100, vi ? "hiệu đường đi, µm" : "path difference, µm", "end");
    },
  };
})());

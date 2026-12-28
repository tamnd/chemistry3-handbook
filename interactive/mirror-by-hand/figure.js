/* A3, chapter 7: one colour, one mirror, two waves; see figure.yaml. */
chbFigure("mirror-by-hand", (function () {
  var W = 460, H = 262, X0 = 20, X1 = 350, ONE = "#1D4ED8", TWO = "#0F6868", BEAM = "#B91C1C";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function curve(hex, wide, d, extra) { return '<path fill="none" stroke-width="' + wide + '" ' + ink("stroke", hex) + (extra || "") + ' d="' + d + '"/>'; }
  function box(x, y, w, h, hex, light) {
    return '<rect x="' + x.toFixed(2) + '" y="' + y.toFixed(2) + '" width="' + w.toFixed(2) + '" height="' + h.toFixed(2) + '" ' + ink("fill", hex) + ' fill-opacity="' + light + '"/>';
  }
  function path(f, x0, x1, n, t) {
    var d = "", k, p;
    for (k = 0; k <= n; k++) { p = f(x0 + (x1 - x0) * k / n); d += (k ? "L" : "M") + t.f2(p[0]) + " " + t.f2(p[1]); }
    return d;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = 2 * v.mirror, late = x / v.wave, light = Math.round(5e7 * (1 + Math.cos(2 * Math.PI * late))) / 1e6, part = late - Math.floor(late);
      return { path: x, late: Math.round(late * 1e6) / 1e6, light: light, say: x === 0 ? "equal" : part === 0 ? "whole" : part === 0.5 ? "half" : "between" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, at = X0 + 20 + 29 * v.mirror, s = (X1 - X0) / 30, first, h = 1.5 * m.light;
      out += line("axis", X0 + 20, 52, X0 + 310, 52);
      for (k = 0; k <= 10; k += 2) out += line("tick", X0 + 20 + 29 * k, 52, X0 + 20 + 29 * k, 56) + text(X0 + 20 + 29 * k, 69, t.num(k, 0));
      out += line("", X0, 32, at, 32, ' stroke-width="1.6" ' + ink("stroke", BEAM)) + box(at, 14, 7, 36, "#475569", 0.8);
      out += text(X0 + 322, 56, vi ? "µm" : "µm", "start");
      out += text(X1, 90, vi ? "từ tấm gương đứng yên" : "from the mirror that stands", "end") + text(X1, 172, vi ? "từ tấm gương chạy" : "from the mirror that moves", "end");
      out += line("grid", X0, 122, X1, 122) + line("grid", X0, 204, X1, 204);
      out += curve(ONE, 1.8, path(function (x) { return [X0 + s * x, 122 - 24 * Math.cos(2 * Math.PI * x / v.wave)]; }, 0, 30, 240, t));
      out += curve(TWO, 1.8, path(function (x) { return [X0 + s * x, 204 - 24 * Math.cos(2 * Math.PI * (x - m.path) / v.wave)]; }, 0, 30, 240, t));
      first = X0 + s * m.path;                                                                                      // the crest that left together with the first one
      out += line("", X0, 98, X0, 246, ' stroke-dasharray="4 3" ' + ink("stroke", ONE)) + line("", first, 180, first, 246, ' stroke-dasharray="4 3" ' + ink("stroke", TWO));
      if (m.path > 0) out += line("", X0, 242, first, 242, ' stroke-width="1.6" ' + ink("stroke", "#1F2328"));
      out += box(385, 230 - h, 34, h, BEAM, 0.45) + '<rect fill="none" stroke-width="1.2" ' + ink("stroke", "#475569") + ' x="385" y="80" width="34" height="150"/>';
      return out + text(402, 70, vi ? "ánh sáng" : "light") + text(402, 247, t.num(m.light, 0) + " %");
    },
  };
})());

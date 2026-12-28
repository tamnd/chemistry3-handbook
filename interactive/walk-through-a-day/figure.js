/* B2, chapter 1: power against time for one invented day; see figure.yaml. The area is the energy. */
chbFigure("walk-through-a-day", (function () {
  var W = 460, H = 240, DARK = "#1F2937", X0 = 48, X1 = 446, Y0 = 192, Y1 = 30, INKS = ["#334155", "#A16207", "#BE123C"];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) {
    return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function axis(x1, y1, x2, y2) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function X(h) { return X0 + h / 24 * (X1 - X0); }
  function Y(p) { return Y0 - p / 500 * (Y0 - Y1); }
  function sum(v) { return 8 * v.a + 13 * v.b + 3 * v.c; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = sum(v) * 0.0036;
      return { area: e, mean: sum(v) / 24, say: e < 9.5 ? "low" : e > 10.5 ? "high" : "same" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, p;
      var parts = [[0, 8, v.a, vi ? "ngủ" : "asleep"], [8, 21, v.b, vi ? "thức" : "awake"], [21, 24, v.c, vi ? "vận động" : "moving"]];
      for (k = 0; k < 3; k++) {
        p = parts[k];
        out += '<rect x="' + X(p[0]).toFixed(1) + '" y="' + Y(p[2]).toFixed(1) + '" width="' + (X(p[1]) - X(p[0])).toFixed(1) + '" height="' + (Y0 - Y(p[2])).toFixed(1) +
          '" fill="' + INKS[k] + '" fill-opacity="0.3" stroke-width="1.3" ' + ink("stroke", INKS[k]) + "/>";
        out += text((X(p[0]) + X(p[1])) / 2, Y0 - 9, p[3]);
      }
      out += axis(X0, Y0, X1, Y0) + axis(X0, Y0, X0, Y1);
      for (k = 0; k <= 24; k += 4) out += axis(X(k), Y0, X(k), Y0 + 4) + text(X(k), Y0 + 17, k);
      for (k = 0; k <= 500; k += 100) out += axis(X0 - 4, Y(k), X0, Y(k)) + text(X0 - 7, Y(k) + 3.5, k, "end");
      out += '<line x1="' + X0 + '" y1="' + Y(m.mean).toFixed(1) + '" x2="' + X1 + '" y2="' + Y(m.mean).toFixed(1) + '" stroke-width="1.5" stroke-dasharray="6 4" ' + ink("stroke", DARK) + "/>";
      out += text(12, 16, vi ? "công suất, W" : "power, W", "start") + text((X0 + X1) / 2, 230, vi ? "thời gian, h" : "time, h");
      return decimals(out + text(X0 + 8, Y1 + 14, (vi ? "diện tích: " : "area: ") + m.area.toFixed(1) + " MJ", "start"), t);
    },
  };
})());

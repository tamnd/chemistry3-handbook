/* F1, chapter 9: the two stretching modes of carbon dioxide, and what one stretched bond does. */
chbFigure("co2-motions", (function () {
  var W = 420, H = 270, BOND1 = "#2F6690", BOND2 = "#B3471B", A = 10, C = 2 * Math.PI * 2.99792458e-5, WS = 1333 * C, WA = 2349 * C;
  var CARBON = 2 * 15.9949 / 12, GAP = 116, DRAW = 3;
  function parts(t, which) {
    var s = A * Math.cos(WS * t), d = A * Math.cos(WA * t);
    return which === 1 ? [s, 0] : which === 2 ? [0, d] : [s / 2, d / 2];
  }
  function cut(d) { return (Math.round(1e3 * d) || 0) / 1e3; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "time" },
    model: function (v) {
      var p = parts(v.time, v.which);
      return { one: cut(p[0] + p[1]), two: cut(p[0] - p[1]), say: ["both", "against", "sum"][v.which - 1] };
    },
    draw: function (v, m, t) {
      var p = parts(v.time, v.which), o = -p[1] / (1 + CARBON), x = [-GAP + DRAW * (o - p[0]), -DRAW * CARBON * o, GAP + DRAW * (o + p[0])];
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', j, k, i, a, b, y, path, colour;
      for (j = -1; j <= 1; j++) out += '<line class="grid" x1="' + (210 + j * GAP) + '" y1="16" x2="' + (210 + j * GAP) + '" y2="114"/>';
      out += '<text class="num" x="410" y="12" text-anchor="end">' + (t.lang === "vi" ? "bước vẽ lớn gấp 3 lần" : "steps drawn 3 times too large") + "</text>";
      for (j = 0; j < 2; j++) {
        a = 210 + x[j] + 20; b = 210 + x[j + 1] - 20;
        path = "M" + t.f2(a) + " 65";
        for (i = 0; i < 12; i++) path += "L" + t.f2(a + (i + 0.5) * (b - a) / 12) + " " + (i % 2 ? 72 : 58);
        out += '<path d="' + path + "L" + t.f2(b) + ' 65" fill="none" stroke="' + (j ? BOND2 : BOND1) + '" stroke-width="2"/>';
      }
      for (j = 0; j < 3; j++) {
        out += '<circle cx="' + t.f2(210 + x[j]) + '" cy="65" r="20" fill="' + (j === 1 ? "#454A52" : "#C30503") + '" stroke="#1F2328"/>' +
          '<text class="symbol" x="' + t.f2(210 + x[j]) + '" y="70" font-size="15" fill="#FFFFFF" text-anchor="middle">' + "OCO"[j] + "</text>";
      }
      var X = function (s) { return 34 + s * 6; };
      for (j = 0; j < 2; j++) {
        y = 150 + 50 * j; colour = j ? BOND2 : BOND1;
        out += '<line class="grid" x1="34" y1="' + y + '" x2="394" y2="' + y + '"/>';
        for (path = "", k = 0; k <= 240; k++) {
          p = parts(k / 4, v.which);
          path += (k ? "L" : "M") + t.f2(X(k / 4)) + " " + t.f2(y - 1.9 * (j ? p[0] - p[1] : p[0] + p[1]));
        }
        out += '<path d="' + path + '" fill="none" stroke="' + colour + '" stroke-width="1.6"/><text class="lab" x="16" y="' + (y + 4) +
          '" text-anchor="middle" style="fill:' + colour + '">' + (j + 1) + "</text>";
      }
      for (k = 0; k <= 60; k += 10) out += '<line class="line" x1="' + X(k) + '" y1="226" x2="' + X(k) + '" y2="230"/><text class="num" x="' + X(k) + '" y="244" text-anchor="middle">' + k + "</text>";
      out += '<line class="line" x1="' + t.f2(X(v.time)) + '" y1="128" x2="' + t.f2(X(v.time)) + '" y2="226" stroke-dasharray="4 3"/>' +
        '<text class="lab" x="210" y="262" text-anchor="middle">' + (t.lang === "vi" ? "thời gian (fs)" : "time (fs)") + "</text>";
      return out;
    },
  };
})());

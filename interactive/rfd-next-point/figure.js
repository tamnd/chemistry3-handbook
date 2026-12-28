/* T6, chapter 2: where the two laws of the opening table are furthest apart. See figure.yaml. */
chbFigure("rfd-next-point", (function () {
  var W = 460, H = 330, X0 = 50, X1 = 440, T = 300, Y0 = 186, Y1 = 34, R0 = 300, R1 = 222, TOP = 20, ONE = "#0F6868", TWO = "#9D174D";
  var ROWS = [[0, 1], [3, 0.96], [6, 0.91], [9, 0.85], [12, 0.8], [15, 0.76], [18, 0.74], [21, 0.69], [24, 0.66]];
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function one(t) { return Math.exp(-0.0175 * t); }
  function two(t) { return 1 / (1 + 0.0205 * t); }
  function gap(t) { return 100 * Math.abs(two(t) - one(t)); }
  function sx(t) { return X0 + (X1 - X0) * t / T; }
  function sy(c) { return Y0 - (Y0 - Y1) * c; }
  function sr(g) { return R0 - (R0 - R1) * g / TOP; }
  function curve(f, s) {
    var d = "", k;
    for (k = 0; k <= T; k += 3) d += (k ? "L" : "M") + sx(k).toFixed(2) + " " + s(f(k)).toFixed(2);
    return d;
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = gap(v.time);
      return { one: one(v.time), two: two(v.time), gap: g, say: g < 2.5 ? "blind" : g < 6 ? "hint" : "clear" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", i, x = sx(v.time), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function text(x, y, s, anchor, hex) {
        return '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + anchor + '"' + (hex ? ' style="fill:' + ink(hex) + '"' : "") + ">" + s + "</text>";
      }
      for (i = 0; i <= 1; i += 0.5) {
        out += '<line class="grid" x1="' + X0 + '" y1="' + t.f2(sy(i)) + '" x2="' + X1 + '" y2="' + t.f2(sy(i)) + '"/>';
        out += '<text class="num" x="' + (X0 - 7) + '" y="' + t.f2(sy(i) + 4) + '" text-anchor="end">' + i + "</text>";
      }
      for (i = 0; i <= 20; i += 10) {
        out += '<line class="grid" x1="' + X0 + '" y1="' + t.f2(sr(i)) + '" x2="' + X1 + '" y2="' + t.f2(sr(i)) + '"/>';
        out += '<text class="num" x="' + (X0 - 7) + '" y="' + t.f2(sr(i) + 4) + '" text-anchor="end">' + i + "</text>";
      }
      for (i = 0; i <= T; i += 50) out += '<text class="num" x="' + t.f2(sx(i)) + '" y="' + (R0 + 15) + '" text-anchor="middle">' + i + "</text>";
      out += '<path class="axis" d="M' + X0 + " " + Y1 + "V" + Y0 + "H" + X1 + "M" + X0 + " " + R1 + "V" + R0 + "H" + X1 + '"/>';
      out += text(X0, 18, vi ? "nồng độ, mol/L" : "concentration, mol/L", "start") + text(X0, R1 - 13, vi ? "khoảng cách, tính bằng số lần sai số" : "gap, in errors of a reading", "start");
      out += text(X1, R0 + 28, vi ? "thời gian, phút" : "time, minutes", "end");
      out += '<path class="path" d="' + curve(one, sy) + '" style="stroke:' + ink(ONE) + ';stroke-dasharray:6 4"/>';
      out += '<path class="path" d="' + curve(two, sy) + '" style="stroke:' + ink(TWO) + '"/>';
      out += '<path class="path" d="' + curve(gap, sr) + '" style="stroke:' + ink("#475569") + '"/>';
      out += text(X1, 50, vi ? "bậc hai" : "second order", "end", TWO) + text(X1, 68, vi ? "bậc một, nét đứt" : "first order, dashed", "end", ONE);
      for (i = 0; i < ROWS.length; i++) out += '<circle cx="' + t.f2(sx(ROWS[i][0])) + '" cy="' + t.f2(sy(ROWS[i][1])) + '" r="3" style="fill:var(--paper, #fff);stroke:var(--ink, #1a1a1a);stroke-width:1.4"/>';
      out += '<line x1="' + t.f2(x) + '" y1="' + t.f2(sy(m.one)) + '" x2="' + t.f2(x) + '" y2="' + t.f2(sy(m.two)) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:2.4"/>';
      out += '<circle cx="' + t.f2(x) + '" cy="' + t.f2(sy(m.one)) + '" r="4" style="fill:' + ink(ONE) + '"/><circle cx="' + t.f2(x) + '" cy="' + t.f2(sy(m.two)) + '" r="4" style="fill:' + ink(TWO) + '"/>';
      out += '<circle cx="' + t.f2(x) + '" cy="' + t.f2(sr(m.gap)) + '" r="4.5" style="fill:var(--ink, #1a1a1a)"/>';
      return decimals(out, t);
    }
  };
})());

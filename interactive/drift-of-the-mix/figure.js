/* M1, chapter 9: the mixture drifts and the new chains follow; see figure.yaml. */
chbFigure("drift-of-the-mix", (function () {
  var W = 460, H = 300, X0 = 42, X1 = 300, Y0 = 222, Y1 = 24, ONE = "#1D4ED8", TWO = "#B45309", GREY = "#64748B";
  var LOTS = [0.52, 0.11, 0.78, 0.35, 0.90, 0.24, 0.67, 0.03, 0.45, 0.83, 0.17, 0.60, 0.97, 0.30, 0.73, 0.40, 0.07, 0.87, 0.56, 0.20];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) { return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' + (extra || "") + "/>"; }
  function bead(x, y, kind) {
    var c = ' cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '"';
    if (kind === "a") return "<circle" + c + ' r="6" ' + ink("fill", ONE) + "/>";
    return "<circle" + c + ' r="5.2" fill="var(--paper, #fff)" stroke-width="1.8" ' + ink("stroke", TWO) + "/><circle" + c + ' r="1.8" ' + ink("fill", TWO) + "/>";
  }
  function state(part) {                                                      // u is the part of B that is left, u to the fourth the part of A
    var lo = 0, hi = 1, want = 2 * (1 - part), u, k, a, f, n;
    for (k = 0; k < 60; k++) { u = (lo + hi) / 2; if (u + Math.pow(u, 4) > want) hi = u; else lo = u; }
    a = Math.pow(u, 4);
    f = part === 0 ? 0.5 : a / (a + u);
    n = 4 * f / (4 * f + 1 - f);
    return [f, n, part === 0 ? 0.8 : 0.5 * (1 - a) / part];
  }
  function px(x) { return X0 + (X1 - X0) * x; }
  function py(y) { return Y0 + (Y1 - Y0) * y; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = state(v.part / 100), r = s.map(function (x) { return Math.round(1e4 * x) / 100; });
      return { left: r[0], now: r[1], all: r[2], say: v.part === 0 ? "start" : s[1] > 0.5 ? "more" : s[1] > 0.1 ? "less" : "end" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, j, d, s;
      var look = [[GREY, "5 3", vi ? "hỗn hợp còn lại" : "the mixture left"], [ONE, "", vi ? "mạch đang hình thành" : "chains that form now"], [TWO, "7 3 2 3", vi ? "tất cả các mạch" : "all chains"]], vals = [m.left, m.now, m.all];
      for (k = 0; k <= 4; k++) out += line("grid", X0, py(k / 4), X1, py(k / 4)) + text(X0 - 6, py(k / 4) + 4, t.num(25 * k, 0), "end");
      out += line("axis", X0, Y0, X1, Y0) + line("axis", X0, Y0, X0, Y1);
      for (k = 0; k <= 5; k++) out += line("tick", px(k / 5), Y0, px(k / 5), Y0 + 4) + text(px(k / 5), Y0 + 17, t.num(20 * k, 0));
      out += text((X0 + X1) / 2, Y0 + 33, vi ? "độ chuyển hóa, %" : "conversion, %") + text(X0 - 30, 13, vi ? "A, %" : "A, %", "start");
      for (j = 0; j < 3; j++) {
        d = "";
        for (k = 0; k <= 98; k += 2) { s = state(k / 100); d += (k ? "L" : "M") + t.f2(px(k / 100)) + " " + t.f2(py(s[j])); }
        out += '<path fill="none" stroke-width="2" ' + (look[j][1] ? 'stroke-dasharray="' + look[j][1] + '" ' : "") + ink("stroke", look[j][0]) + ' d="' + d + '"/>';
      }
      out += line("", px(v.part / 100), Y0, px(v.part / 100), Y1, ' stroke-width="1.1" ' + ink("stroke", "#1F2328"));
      for (j = 0; j < 3; j++) {
        out += '<circle cx="' + px(v.part / 100).toFixed(1) + '" cy="' + py(vals[j] / 100).toFixed(1) + '" r="4.5" ' + ink("fill", look[j][0]) + "/>";
        k = 60 + 46 * [2, 1, 0][j];
        out += line("", 312, k - 4, 330, k - 4, ' stroke-width="2.4" ' + (look[j][1] ? 'stroke-dasharray="' + look[j][1] + '" ' : "") + ink("stroke", look[j][0])) + text(312, k + 13, look[j][2], "start") + text(336, k, t.num(vals[j], 0) + " %", "start");
      }
      out += text(42, 283, vi ? "một mạch lúc này" : "a chain of now", "start");
      for (k = 0; k < 20; k++) { if (k) out += line("", 160 + 14.4 * (k - 1), 279, 160 + 14.4 * k, 279, ' stroke-width="1.3" ' + ink("stroke", "#1F2328")); }
      for (k = 0; k < 20; k++) out += bead(160 + 14.4 * k, 279, LOTS[k] < m.now / 100 ? "a" : "b");
      return out;
    },
  };
})());

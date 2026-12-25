/* B2, chapter 8: a chain of 18 with one cis double bond, and where the bond stands when it comes to the handle; see figure.yaml. */
chbFigure("problem-mixed-chain", (function () {
  var W = 460, H = 262, DARK = "#1F2937", GREEN = "#0F6868", RED = "#BE123C", GREY = "#6B7280", XC = 392, YC = 74, DX = 13.5, B = 15.6;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, s, anchor) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function axis(x1, y1, x2, y2) { return '<line class="axis" x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '"/>'; }
  function line(x1, y1, x2, y2, hex, w, dash) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + " " + ink("stroke", hex) + "/>";
  }
  function box(x, y, w, h, hex, o) {
    return '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(Math.max(h, 0)) + '" fill="' + hex + '" fill-opacity="' + o + '" stroke-width="1.3" ' + ink("stroke", hex) + "/>";
  }
  function dot(x, y, r, hex) { return '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + r + '" ' + ink("fill", hex) + "/>"; }
  function beads(x, y, n, hex, r, d) {
    var s = n > 1 ? line(x, y, x + (n - 1) * d, y, hex, 1.4) : "", i;
    for (i = 0; i < n; i++) s += dot(x + i * d, y, r, hex);
    return s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var odd = v.p % 2, q = v.p - 2 * v.r, e = odd ? 3 : 4;
      return { c: 18 - 2 * v.r, q: q >= e ? q : 0, d: odd ? -1.5 : -2.5, w: odd ? 118.5 : 117.5, say: q < e ? "gone" : q === e ? (odd ? "odd" : "even") : "way" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', g = v.p % 2 ? 1 : -1, P = [[0, 0], [XC, YC]], j, a, b, hex = m.say === "way" ? DARK : RED;
      for (j = 2; j <= m.c; j++) {
        a = P[j - 1];
        if (!m.q || j <= m.q + 1) P.push([XC - (j - 1) * DX, YC + (j % 2 ? 0 : g * B / 2)]);
        else if ((j - m.q) % 2 === 0) P.push([a[0], a[1] + B]);
        else P.push([a[0] - DX, a[1] + B / 2]);
      }
      for (j = 1; j < m.c; j++) out += line(P[j][0], P[j][1], P[j + 1][0], P[j + 1][1], j === m.q ? hex : DARK, 1.8);
      if (m.q) {
        a = P[m.q]; b = P[m.q + 1];
        out += line(a[0] - 0.5, a[1] + 4.6, b[0] + 2.4, b[1] + 3, hex, 1.8) + text(a[0], a[1] - 8, "C" + m.q);
      }
      out += line(XC - 2, YC, XC - 2, YC - 15 * g, DARK, 1.6) + line(XC + 2, YC, XC + 2, YC - 15 * g, DARK, 1.6) + text(XC, YC - 15 * g + (g > 0 ? -4 : 13), "O");
      out += line(XC, YC, XC + 10, YC + 6 * g, DARK, 1.6) + text(XC + 15, YC + 7 * g + 4, "S") + text(XC + 21, YC + 7 * g + 4, "\u2212CoA", "start") + text(XC + 3, YC + (g > 0 ? 17 : -9), "C1", "end");
      out += text(20, 20, (vi ? "lúc đầu: C" : "at the start: C") + v.p, "start");
      out += text(20, 172, vi ? "nhóm acetyl đã cắt" : "acetyl groups cut off", "start");
      for (j = 0; j < v.r; j++) out += beads(26 + 34 * (j % 4), 192 + 20 * Math.floor(j / 4), 2, GREEN, 5, 12);
      return out;
    },
  };
})());

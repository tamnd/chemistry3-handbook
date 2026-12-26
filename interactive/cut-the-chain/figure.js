/* B2, chapter 8: a chain is taken apart, four acts for each pair of carbon atoms; see figure.yaml. */
chbFigure("cut-the-chain", (function () {
  var W = 460, H = 250, DARK = "#1F2937", GREEN = "#0F6868", BLUE = "#1D4ED8", SULFUR = "#A16207", RED = "#BE123C", XC = 384, YH = 62, YL = 70, DX = 13.5;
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
  function tray(x, y, square) {
    var s = square ? '<rect x="' + f1(x - 7) + '" y="' + f1(y - 7) + '" width="14" height="14" rx="2" fill="' + BLUE + '" fill-opacity="0.15" stroke-width="1.4" ' + ink("stroke", BLUE) + "/>"
      : '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="7.5" fill="' + BLUE + '" fill-opacity="0.15" stroke-width="1.4" ' + ink("stroke", BLUE) + "/>";
    return s + dot(x - 2.8, y, 1.7, BLUE) + dot(x + 2.8, y, 1.7, BLUE);
  }
  function X(j) { return XC - (j - 1) * DX; }
  function Y(j) { return j % 2 ? YH : YL; }
  function second(j) { return line(X(j) - 2, Y(j) + (j % 2 ? 5 : -5), X(j + 1) + 2, Y(j + 1) + (j % 2 ? 1.6 : -1.6), RED, 1.8); }
  function onto(j, s, hex, twice) {
    var x = X(j), o = twice ? line(x - 2, YH, x - 2, YH - 14, hex, 1.6) + line(x + 2, YH, x + 2, YH - 14, hex, 1.6) : line(x, YH, x, YH - 14, hex, 1.6);
    return o + text(x, YH - 18, s);
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = Math.min(Math.floor(v.a / 4), v.n / 2 - 1), last = r === v.n / 2 - 1, k = last ? 0 : v.a % 4;
      return { c: v.n - 2 * r, s: r + (k > 0 ? 1 : 0), o: r + (k > 2 ? 1 : 0), p: r + (last ? 1 : 0), say: last ? "end" : v.a === 0 ? "start" : ["cut", "one", "two", "three"][k] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', j, hex = m.say === "end" ? GREEN : DARK;
      for (j = 1; j < m.c; j++) out += line(X(j), Y(j), X(j + 1), Y(j + 1), hex, 1.8);
      out += onto(1, "O", hex, true) + line(XC, YH, XC + 10, YL - 2, hex, 1.6) + text(XC + 15, YL + 4, "S") + text(XC + 21, YL + 4, "\u2212CoA", "start");
      out += text(X(1), YH + 23, "1") + text(X(2), YH + 27, "2");
      if (m.c > 2) out += text(X(3), YH + 23, "3");
      if (m.say === "one") out += second(2);
      if (m.say === "two") out += onto(3, "OH", RED, false);
      if (m.say === "three") out += onto(3, "O", RED, true) + line((X(2) + X(3)) / 2, YH - 8, (X(2) + X(3)) / 2, YL + 8, GREEN, 1.6, "3 2");
      out += text(20, 116, vi ? "nhóm acetyl trên coenzyme A" : "acetyl groups on coenzyme A", "start");
      for (j = 0; j < m.p; j++) out += beads(26 + 34 * j, 133, 2, GREEN, 5, 12);
      out += text(20, 164, vi ? "khay vuông, FADH\u2082" : "square trays, FADH\u2082", "start");
      for (j = 0; j < m.s; j++) out += tray(28 + 22 * j, 180, true);
      out += text(20, 211, vi ? "khay tròn, NADH" : "round trays, NADH", "start");
      for (j = 0; j < m.o; j++) out += tray(28 + 22 * j, 227, false);
      return out;
    },
  };
})());

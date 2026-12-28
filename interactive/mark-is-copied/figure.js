/* B3, chapter 3: a methyl mark at a place CG through n copyings. The old strand keeps its mark, and the enzyme marks the new strand at f of 100 such places. So one copying leaves
   (1 + f/100)/2 of the share of marked strands; see figure.yaml. The still twin is figs/B3/b3-03-mark-is-copied.py. */
chbFigure("mark-is-copied", (function () {
  var W = 440, H = 312, OLD = "#1E3A8A", NEW = "#6D8FD8", MARK = "#BE123C", GREY = "#6B7280";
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
  function left(n, f) { return Math.pow((1 + f / 100) / 2, n); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var before = v.n ? left(v.n - 1, v.f) : 1;
      return { share: 100 * left(v.n, v.f), both: v.n ? before * v.f : 100, one: v.n ? before * (100 - v.f) : 0, say: v.n === 0 ? "start" : v.f === 0 ? "none" : v.f === 100 ? "all" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x, y, z, s, both = Math.round(m.both), one = Math.min(100 - both, Math.round(m.one));
      out += text(14, 18, vi ? "100 chỗ CG trên những mạch kép sau lần sao chép này" : "100 places CG on double strands after this copying", "start");
      for (k = 0; k < 100; k++) {
        x = 16 + 20.6 * (k % 20); y = 36 + 26 * Math.floor(k / 20); z = k * 37 % 100;
        s = z < both ? 2 : z < both + one ? 1 : 0;
        out += line(x, y, x + 15, y, v.n ? OLD : OLD, 3) + line(x, y + 6, x + 15, y + 6, v.n ? NEW : OLD, 3);
        if (s) out += '<circle cx="' + f1(x + 5) + '" cy="' + f1(y - 3) + '" r="3.4" ' + ink("fill", MARK) + "/>";
        if (s === 2) out += '<circle cx="' + f1(x + 10) + '" cy="' + f1(y + 9) + '" r="3.4" ' + ink("fill", MARK) + "/>";
      }
      function X(n) { return 60 + 24 * n; }
      function Y(p) { return 282 - 0.92 * p; }
      out += axis(X(0), Y(0), X(10) + 8, Y(0)) + axis(X(0), Y(0), X(0), Y(100) - 6);
      [0, 50, 100].forEach(function (p) { out += axis(X(0) - 4, Y(p), X(0), Y(p)) + text(X(0) - 8, Y(p) + 4, p, "end"); });
      [0, 2, 4, 6, 8, 10].forEach(function (n) { out += axis(X(n), Y(0), X(n), Y(0) + 4) + text(X(n), Y(0) + 17, n); });
      out += text(X(0) + 6, Y(100) - 8, vi ? "phần trăm số mạch có dấu" : "marked strands, percent", "start") + text(X(10) + 14, Y(0) + 17, vi ? "lần sao chép" : "copyings", "start");
      for (k = 0; k < 10; k++) out += line(X(k), Y(100 * left(k, v.f)), X(k + 1), Y(100 * left(k + 1, v.f)), GREY, 1.4);
      for (k = 0; k <= 10; k++) out += '<circle cx="' + f1(X(k)) + '" cy="' + f1(Y(100 * left(k, v.f))) + '" r="' + (k === v.n ? 6 : 2.6) + '" ' + ink("fill", k === v.n ? MARK : GREY) + "/>";
      [[OLD, vi ? "mạch cũ" : "old strand"], [NEW, vi ? "mạch mới" : "new strand"]].forEach(function (e, i) { out += line(334, 208 + 20 * i, 352, 208 + 20 * i, e[0], 3) + text(358, 212 + 20 * i, e[1], "start"); });
      return out + '<circle cx="343" cy="248" r="3.4" ' + ink("fill", MARK) + "/>" + text(358, 252, vi ? "dấu methyl" : "methyl mark", "start");
    },
  };
})());

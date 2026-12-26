/* B1, chapter 11: the number p = v/(a l) of a lipid with one tail or two, and the field in which it lies. The still picture is
   figs/B1/b1-11-slide-the-tail.py. */
chbFigure("slide-the-tail", (function () {
  var W = 440, H = 300, HEAD = "#4D7C0F", FILL = "#B8CBA0", TAIL = "#A16207", SKIN = "#D9C19B", MARK = "#BE123C", LIMITS = [0, 1 / 3, 1 / 2, 1, 1.2];
  var NAMES = ["ball", "rod", "sheet", "over"];
  function length(n) { return 0.15 + 0.1265 * n; }
  function volume(n) { return 0.0274 + 0.0269 * n; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = Math.round(v.tails) * volume(v.carbons) / (v.head * length(v.carbons)), k = p <= 1 / 3 ? 0 : p <= 1 / 2 ? 1 : p <= 1 ? 2 : 3;
      return { p: p, l: length(v.carbons), say: NAMES[k] };
    },
    draw: function (v, m, t) {
      var f = t.f2, vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', now = NAMES.indexOf(m.say), i, k;
      var words = vi ? ["quả cầu", "que", "lớp kép", "lật ngược"] : ["ball", "rod", "sheet", "turned over"];
      function line(x1, y1, x2, y2, c, w) { out += '<line x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '" stroke="' + c + '" stroke-width="' + w + '" stroke-linecap="round"/>'; }
      function disc(x, y, r) { out += '<circle cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '" fill="' + FILL + '" stroke="' + HEAD + '" stroke-width="1.2"/>'; }
      function text(x, y, s, c) { out += '<text class="lab" x="' + f(x) + '" y="' + f(y) + '" text-anchor="middle"' + (c ? ' style="font-weight:600;fill:' + c + '"' : "") + ">" + s + "</text>"; }
      /* the four forms, the one of now in a frame */
      for (k = 0; k < 4; k++) {
        var x = 58 + 108 * k, y = 56;
        out += '<rect x="' + (x - 50) + '" y="8" width="100" height="112" rx="6" fill="' + (k === now ? "#FFFFFF" : "none") + '" stroke="' + (k === now ? MARK : "#C9CED6") + '" stroke-width="' + (k === now ? 2 : 1) + '"/>';
        if (k === 0 || k === 3) for (i = 0; i < 12; i++) {
          var c = Math.cos(i * Math.PI / 6), s = Math.sin(i * Math.PI / 6), a = k ? 14 : 31, b = k ? 36 : 4;
          line(x + a * c, y + a * s, x + b * c, y + b * s, TAIL, 1.6); disc(x + a * c, y + a * s, k ? 3.4 : 5);
        } else for (i = 0; i < 8; i++) [-1, 1].forEach(function (s) {
          var u = x - 38.5 + 11 * i, h = k === 1 ? 20 : 24;
          line(u, y + s * h, u, y + s * 2, TAIL, 1.6); disc(u, y + s * h, 4.6);
          if (k === 1 && (i === 0 || i === 7) && s === 1) disc(u + (i ? 5 : -5), y, 4.6);
        });
        text(x, 112, words[k], k === now ? MARK : "");
      }
      /* the scale of p */
      function X(p) { return 180 + 200 * p; }
      ["#B8CBA0", "#D8E3CC", "#EDF2E8", "#F2CBD3"].forEach(function (c, j) { out += '<rect x="' + f(X(LIMITS[j])) + '" y="196" width="' + f(X(LIMITS[j + 1]) - X(LIMITS[j])) + '" height="26" fill="' + c + '"/>'; });
      line(X(0), 222, X(1.2), 222, "#1a1a1a", 1.2);
      [["0", 0], ["1/3", 1 / 3], ["1/2", 1 / 2], ["1", 1]].forEach(function (r) { line(X(r[1]), 222, X(r[1]), 227, "#1a1a1a", 1); text(X(r[1]) + (r[0] === "1/3" ? -4 : r[0] === "1/2" ? 5 : 0), 243, r[0]); });
      line(X(m.p), 190, X(m.p), 226, MARK, 3);
      text(X(m.p), 182, "p", MARK);
      /* the molecule: 40 px for one nanometre */
      var r = 40 * Math.sqrt(v.head / Math.PI), n = Math.round(v.tails), l = 40 * m.l, top = 166;
      out += '<rect x="' + f(78 - r) + '" y="' + top + '" width="' + f(2 * r) + '" height="' + f(l) + '" fill="none" stroke="#6B7280" stroke-width="1" stroke-dasharray="4 3"/>';
      for (i = 0; i < n; i++) line(78 + (n === 1 ? 0 : i ? 6 : -6), top, 78 + (n === 1 ? 0 : i ? 6 : -6), top + l, SKIN, 9.5), line(78 + (n === 1 ? 0 : i ? 6 : -6), top, 78 + (n === 1 ? 0 : i ? 6 : -6), top + l, TAIL, 1.4);
      out += '<ellipse cx="78" cy="' + top + '" rx="' + f(r) + '" ry="' + f(0.42 * r) + '" fill="' + FILL + '" stroke="' + HEAD + '" stroke-width="1.4"/>';
      line(180, 276, 220, 276, "#1a1a1a", 1.4); line(180, 272, 180, 280, "#1a1a1a", 1.2); line(220, 272, 220, 280, "#1a1a1a", 1.2);
      return out + '<text class="lab" x="228" y="281">1 nm</text>';
    },
  };
})());

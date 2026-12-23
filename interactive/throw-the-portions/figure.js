/* P4, chapter 9: ten portions thrown into five springs, all 1001 ways equally likely; the same throws as throws(seed) in figs/P4/_p4_09.py; see figure.yaml. */
chbFigure("throw-the-portions", (function () {
  var W = 460, H = 260, X0 = 222, X1 = 440, Y0 = 206, Y1 = 40, COUNT = 126 / 1001;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }

  function play(seed, n) {                                      // n throws: four walls among 14 places, and the gaps between the walls are the portions
    var x = seed * 7919 + 1, good = 0, run = [], last, i, k, walls, w;
    for (i = 0; i < n; i++) {
      walls = [];
      while (walls.length < 4) {
        x = x * 48271 % 2147483647;
        k = Math.floor(x / 2147483647 * 14);
        if (walls.indexOf(k) < 0) walls.push(k);
      }
      walls.sort(function (a, b) { return a - b; });
      w = [-1].concat(walls, [14]);
      last = [0, 1, 2, 3, 4].map(function (j) { return w[j + 1] - w[j] - 1; });
      if (last[0] >= 5) good++;
      run.push(good / (i + 1));
    }
    return { good: good, run: run, last: last };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = play(v.seed, v.n);
      return { good: g.good, share: g.good / v.n, marked: g.last[0], say: v.n < 100 ? (g.last[0] >= 5 ? "enough" : "too-few") : "many" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", g = play(v.seed, v.n), top = m.share > 0.3 ? 1 : 0.3, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, j, x, pts = "", hex;
      out += text("num", 100, 24, (vi ? "lần gieo " : "throw ") + v.n);
      for (i = 0; i < 5; i++) {                                 // the last throw, as columns
        x = 28 + 36 * i;
        hex = i ? "#1D4ED8" : "#BE123C";
        out += line("", x - 14, Y0, x + 14, Y0, ' stroke-width="2.4" ' + ink("stroke", i ? "#475569" : "#BE123C"));
        for (j = 0; j < g.last[i]; j++) out += '<circle r="7" ' + ink("fill", hex) + ' fill-opacity="0.65" cx="' + x + '" cy="' + (Y0 - 10 - 16 * j) + '"/>';
      }
      out += line("", 10, Y0 - 82, 46, Y0 - 82, ' stroke-width="1.6" stroke-dasharray="4 3" ' + ink("stroke", "#BE123C")) + text("num", 100, Y0 + 20, vi ? "đỏ: cần năm phần" : "red: five are needed");
      function px(n) { return X0 + (X1 - X0) * n / v.n; }
      function py(s) { return Y0 - (Y0 - Y1) * Math.min(s, top) / top; }
      (top === 1 ? [0, 0.5, 1] : [0, 0.1, 0.2, 0.3]).forEach(function (s) { out += line("grid", X0, py(s), X1, py(s)) + text("num", X0 - 6, py(s) + 4, t.num(s, s ? 1 : 0), "end"); });
      out += line("axis", X0, Y0, X1, Y0) + line("axis", X0, Y0, X0, Y1 - 6) + text("num", X0, 24, vi ? "phần các lần gieo tốt" : "share of good throws", "start") + text("num", X1, Y0 + 20, String(v.n), "end") +
        text("num", (X0 + X1) / 2, Y0 + 20, vi ? "số lần gieo" : "throws");
      out += line("", X0, py(COUNT), X1, py(COUNT), ' stroke-width="1.4" stroke-dasharray="5 4" ' + ink("stroke", "#BE123C"));
      g.run.forEach(function (s, i) { pts += (i ? "L" : "M") + t.f2(px(i + 1)) + " " + t.f2(py(s)); });
      out += '<path fill="none" stroke-width="2" ' + ink("stroke", "#1D4ED8") + ' d="' + pts + '"/><circle r="4.5" ' + ink("fill", "#1D4ED8") + ' cx="' + t.f2(px(v.n)) + '" cy="' + t.f2(py(m.share)) + '"/>';
      return out + text("num", X1, Y0 + 42, (vi ? "nét đứt: đếm được " : "dashed: the count, ") + t.num(COUNT, 3), "end");
    },
  };
})());

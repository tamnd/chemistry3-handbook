/* P4, chapter 9: one invented molecule and its hits; the same steps as life(p, n) in figs/P4/_p4_09.py; see figure.yaml. */
chbFigure("follow-one-molecule", (function () {
  var W = 460, H = 250, X0 = 48, X1 = 440, Y0 = 200, UNIT = 52;
  // the share of hits that make it hot, the openings of a hot one per ns, and the hits per ns and Pa
  var GIFT = 1 / 8, OPEN = 1, PER = 7e-5;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }

  function life(p, n) {                                         // the hits as [time in ns, energy after it, 1 = the threshold], and the time of the end
    var s = n * 104729 + 3, hits = [], time = 0, e = 0, i, wait, last, gift;
    function u() { s = s * 48271 % 2147483647; return s / 2147483647; }
    for (i = 0; i < 50; i++) u();
    while (true) {
      wait = -Math.log(u()) / (PER * p);
      last = -Math.log(u()) / OPEN;
      gift = u();
      if (e >= 1 && last < wait) return { hits: hits, end: time + last };
      time += wait;
      e = -Math.log(gift) / Math.log(1 / GIFT);
      hits.push([time, e]);
    }
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = Math.pow(10, v.q), l = life(p, v.n), all = l.hits.length, over = v.show > all, k = Math.min(v.show, all);
      return { p: p, hits: k, time: over ? l.end : l.hits[k - 1][0], mean: 1 / (GIFT * PER * p) + 1 / (GIFT * OPEN),
        say: over ? "apart" : l.hits[k - 1][1] >= 1 ? "hot" : "cool" };
    },
    draw: function (v, m, t) {
      var l = life(m.p, v.n), vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', a = 0, e = 0, i, h, x, step, s;
      function px(time) { return X0 + (X1 - X0) * time / (l.end * 1.04); }
      function py(en) { return Y0 - UNIT * Math.min(en, 3); }
      step = Math.pow(10, Math.floor(Math.log10(l.end)));
      if (l.end / step < 2) step /= 5; else if (l.end / step < 5) step /= 2;
      for (s = step; s <= l.end; s += step) out += line("tick", px(s), Y0, px(s), Y0 + 5) + text("num", px(s), Y0 + 19, t.num(s, step < 1 ? 1 : 0));
      out += line("axis", X0, Y0, X1, Y0) + line("axis", X0, Y0, X0, 34) + text("num", X0 - 6, Y0 + 4, "0", "end") + text("num", X0 - 6, py(1) + 4, "E₀", "end");
      out += text("num", X0 - 6, 24, vi ? "năng lượng" : "energy", "start") + text("num", X1, Y0 + 40, vi ? "thời gian, ns" : "time, ns", "end");
      out += line("", X0, py(1), X1, py(1), ' stroke-width="1.2" stroke-dasharray="5 4" ' + ink("stroke", "#BE123C"));
      for (i = 0; i < m.hits; i++) {
        h = l.hits[i];
        out += line("", px(a), py(e), px(h[0]), py(e), ' stroke-width="' + (e >= 1 ? 3.4 : 2) + '" ' + ink("stroke", e >= 1 ? "#BE123C" : "#1D4ED8"));
        out += line("", px(h[0]), py(e), px(h[0]), py(h[1]), ' stroke-width="0.8" ' + ink("stroke", "#64748B")) + line("tick", px(h[0]), Y0, px(h[0]), Y0 - 5);
        a = h[0];
        e = h[1];
      }
      x = px(a);
      if (m.say === "apart") {
        out += line("", x, py(e), px(l.end), py(e), ' stroke-width="3.4" ' + ink("stroke", "#BE123C"));
        x = px(l.end);
        out += '<circle r="8" ' + ink("fill", "#B45309") + ' cx="' + t.f2(x - 9) + '" cy="' + t.f2(py(e)) + '"/><circle r="8" ' + ink("fill", "#B45309") + ' cx="' + t.f2(x + 9) + '" cy="' + t.f2(py(e)) + '"/>';
      } else out += '<circle r="7" ' + ink("fill", e >= 1 ? "#BE123C" : "#1D4ED8") + ' cx="' + t.f2(x) + '" cy="' + t.f2(py(e)) + '"/>';
      return out + text("num", X1, 24, vi ? "một phân tử tưởng tượng" : "one invented molecule", "end");
    },
  };
})());

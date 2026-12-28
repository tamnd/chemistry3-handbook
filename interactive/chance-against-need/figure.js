/* B3, chapter 6: the chance places of a signal of n letters, letters on both strands divided by 4^n. TOTAL is the number of letters on both strands of E. coli and of one human set.
   The still twin is figs/B3/b3-06-chance-against-need.py. */
chbFigure("chance-against-need", (function () {
  var W = 440, H = 290, X0 = 74, Y0 = 236, GW = 340, GH = 190, TOTAL = [9.28e6, 6.11e9], INK = ["#0F6868", "#BE123C"], LOW = -4, HIGH = 10;
  function places(n, who) { return TOTAL[who - 1] / Math.pow(4, n); }
  function X(n) { return X0 + GW * n / 20; }
  function Y(c) { return Y0 - GH * (Math.log(c) / Math.LN10 - LOW) / (HIGH - LOW); }
  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var c = places(v.n, v.who); return { places: c, say: c >= 1000 ? "crowd" : c >= 1 ? "some" : "safe" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      [[1e-3, vi ? "0,001" : "0.001"], [1, "1"], [1e3, "1000"], [1e6, vi ? "1 triệu" : "1 million"], [1e9, vi ? "1 tỉ" : "1 billion"]].forEach(function (e) {
        out += '<line class="' + (e[0] === 1 ? "axis" : "grid") + '"' + (e[0] === 1 ? ' stroke-dasharray="5 4"' : "") + ' x1="' + X0 + '" x2="' + (X0 + GW) + '" y1="' + Y(e[0]).toFixed(1) + '" y2="' + Y(e[0]).toFixed(1) + '"/>' + text(X0 - 6, Y(e[0]) + 4, e[1], "end");
      });
      for (k = 0; k <= 20; k += 5) out += text(X(k), Y0 + 17, k);
      out += '<path class="axis" fill="none" d="M' + X0 + " " + (Y0 - GH) + "V" + Y0 + "H" + (X0 + GW) + '"/>' + text(X0 + GW / 2, 276, vi ? "số chữ của tín hiệu" : "letters in the signal") + text(8, 24, vi ? "số chỗ trùng ngẫu nhiên" : "places by chance", "start");
      [1, 2].forEach(function (who) {
        var here = who === v.who, last = Math.min(20, (Math.log(TOTAL[who - 1]) / Math.LN10 - LOW) / (Math.log(4) / Math.LN10));
        out += '<line stroke-width="' + (here ? 3 : 1.6) + '" stroke-opacity="' + (here ? 1 : 0.45) + '" ' + mix("stroke", INK[who - 1]) + ' x1="' + X(0) + '" y1="' + Y(TOTAL[who - 1]).toFixed(1) + '" x2="' + X(last).toFixed(1) + '" y2="' + Y(places(last, who)).toFixed(1) + '"/>';
        if (here) for (k = 1; k <= last; k++) out += '<circle r="2.6" cx="' + X(k).toFixed(1) + '" cy="' + Y(places(k, who)).toFixed(1) + '" ' + mix("fill", INK[who - 1]) + "/>";
      });
      out += text(X(2.2), Y(places(2.2, 1)) + 22, "E. coli", "end") + text(X(8), Y(places(8, 2)) - 10, vi ? "người" : "human", "start");
      var c = places(v.n, v.who), y = Math.min(Y0, Y(c));
      out += '<line class="axis" stroke-dasharray="4 4" x1="' + X(v.n).toFixed(1) + '" x2="' + X(v.n).toFixed(1) + '" y1="' + y.toFixed(1) + '" y2="' + Y0 + '"/><circle r="6" cx="' + X(v.n).toFixed(1) + '" cy="' + y.toFixed(1) + '" ' + mix("fill", INK[v.who - 1]) + "/>";
      return out;
    },
  };
})());

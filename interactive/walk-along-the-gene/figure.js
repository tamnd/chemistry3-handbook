/* B3, chapter 6: the bubble walks along the first letters of the gene of insulin (GENE, from figs/B3/_b3_numbers.py). After n letters the last ten sit on the read strand,
   and the pairs n - 11 to n + 1 are open. The still twin is figs/B3/b3-06-walk-along-the-gene.py. */
chbFigure("walk-along-the-gene", (function () {
  var W = 440, H = 270, GENE = "AGCCCTCCAGGACAGGCTGCATCAGAAGAGGCCATCAAGCAG", SHOW = 26, P = 15, X0 = 24, TOP = 128, LOW = 172;
  var FILL = { A: "#14532D", C: "#2563EB", G: "#F5C451", T: "#E0705A", U: "#E0705A" }, SIGN = { A: "#FFFFFF", C: "#FFFFFF", G: "#111111", T: "#111111", U: "#111111" }, PAIR = { A: "T", C: "G", G: "C", T: "A" };
  var READ = "#1E3A8A", PRINTED = "#8FA8E3", RNA = "#86198F", BODY = "#0F6868";
  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, more) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (more || "") + ">" + s + "</text>"; }
  function tile(x, y, a) { return '<rect x="' + (x - 6.5).toFixed(1) + '" y="' + (y - 8) + '" width="13" height="16" rx="2" fill="' + FILL[a] + '"/><text x="' + x.toFixed(1) + '" y="' + (y + 4) + '" text-anchor="middle" font-size="11" fill="' + SIGN[a] + '">' + a + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { out: v.n - 1, hold: Math.min(v.n, 10), open: Math.min(13, v.n + 1), say: v.n < 2 ? "start" : v.n <= 10 ? "short" : v.n >= 36 ? "end" : "walk" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = v.n, first = Math.max(0, Math.min(GENE.length - SHOW, n - 16)), a = n - 12, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      function X(i) { return X0 + 12 + (i - first) * P; }
      function gap(i) { return i > a && i < n ? 20 : i === n || (i === a && a >= 0) ? 11 : 0; }
      var l = Math.max(X0 - 6, X(a) - 14), r = X(n) + 14;
      out += '<rect x="' + l.toFixed(1) + '" y="84" width="' + (r - l).toFixed(1) + '" height="132" rx="34" fill="' + BODY + '" fill-opacity="0.13" stroke="' + BODY + '" stroke-opacity="0.5"/>';
      var up = [], down = [];
      for (k = first; k < first + SHOW; k++) { up.push(X(k).toFixed(1) + " " + (TOP - 9 - gap(k))); down.push(X(k).toFixed(1) + " " + (LOW + 9 + gap(k) / 2)); }
      out += '<path fill="none" stroke-width="3" ' + mix("stroke", PRINTED) + ' d="M' + up.join("L") + '"/><path fill="none" stroke-width="3" ' + mix("stroke", READ) + ' d="M' + down.join("L") + '"/>';
      for (k = first; k < first + SHOW; k++) {
        if (!gap(k)) out += '<line class="axis" x1="' + X(k).toFixed(1) + '" x2="' + X(k).toFixed(1) + '" y1="' + TOP + '" y2="' + LOW + '"/>';
        out += tile(X(k), TOP - gap(k), GENE[k]) + tile(X(k), LOW + gap(k) / 2, PAIR[GENE[k]]);
      }
      var h = Math.max(0, n - 10), y = LOW - 9;
      if (h > first) {                                         // the older letters hang out at the back
        var x = X(h) - 7, tx = Math.max(12, x - 150), cx = Math.max(tx + 4, x - 40);
        out += '<path fill="none" stroke-width="3" ' + mix("stroke", RNA) + ' d="M' + x.toFixed(1) + " " + y + "C" + (x - 26).toFixed(1) + " " + y + " " + (x - 6).toFixed(1) + " 62 " + cx.toFixed(1) + " 58L" + tx.toFixed(1) + ' 58"/>' + text(tx, 50, "5\u2032", "start");
      } else out += text(X(h) - 9, y + 4, "5\u2032", "end");
      for (k = h; k < n; k++) out += tile(X(k), y, GENE[k].replace("T", "U"));
      out += text(X(n - 1) + 9, y + 4, "3\u2032", "start");
      out += text(12, 24, (vi ? "bản tin: " : "message: ") + n + (vi ? " chữ" : n === 1 ? " letter" : " letters"), "start") + text(W - 12, 24, vi ? "máy đi sang phải \u2192" : "the machine goes to the right \u2192", "end");
      out += text(X(first) - 21, TOP + 4, "5\u2032", "end") + text(X(first) - 21, LOW + 6 + 0.7 * gap(first), "3\u2032", "end") + text(X(first + SHOW - 1) + 9, TOP + 4, "3\u2032", "start") + text(X(first + SHOW - 1) + 9, LOW + 4, "5\u2032", "start");
      [[PRINTED, vi ? "mạch in trong sách" : "printed strand", 12], [READ, vi ? "mạch được đọc" : "read strand", 162], [RNA, vi ? "bản tin" : "message", 292]].forEach(function (e) {
        out += '<line x1="' + e[2] + '" x2="' + (e[2] + 20) + '" y1="250" y2="250" stroke-width="4" ' + mix("stroke", e[0]) + "/>" + text(e[2] + 26, 254, e[1], "start");
      });
      return out;
    },
  };
})());

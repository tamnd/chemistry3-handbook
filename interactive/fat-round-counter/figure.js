/* O2, chapter 7: the fat factory counts. The start has two carbon atoms; each round brings three and loses one as carbon dioxide. The still twin
   is figs/O2/o2-07-fat-grows-by-two.py. */
chbFigure("fat-round-counter", (function () {
  var W = 440, H = 190, ORANGE = "#B45309", GREY = "#6B7280";
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.rounds;
      return { chain: 2 + 2 * n, lost: n, brought: 2 + 3 * n, say: n === 0 ? "start" : n === 7 ? "end" : "round" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], N = m.chain, i, at = [];
      function ink(hex) { return "fill:color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
      function text(x, y, word, more) { out.push('<text class="lab" text-anchor="middle" x="' + t.f2(x) + '" y="' + t.f2(y) + '" style="font-size:14px;' + (more || "") + '">' + word + "</text>"); }
      for (i = 0; i < N; i++) at.push([W / 2 + 25 * (i - (N - 1) / 2), 66 + (i % 2 ? -7 : 7)]);
      out.push('<polyline class="line" fill="none" style="fill:none;stroke-width:2" points="' + at.map(function (p) { return t.f2(p[0]) + "," + t.f2(p[1]); }).join(" ") + '"/>');
      at.forEach(function (p, k) {
        var fresh = v.rounds > 0 && k < 2;
        out.push('<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="9.5" style="fill:' + (fresh ? ORANGE : GREY) + ';stroke:var(--ink, #1a1a1a);stroke-width:1"/>');
      });
      text(W / 2, 24, (vi ? "mạch có " : "a chain of ") + N + (vi ? " nguyên tử carbon" : " carbon atoms"), "font-weight:700");
      if (v.rounds) text(Math.max(92, (at[0][0] + at[1][0]) / 2), 100, vi ? "mới trong vòng này" : "new in this round", ink(ORANGE));
      for (i = 0; i < v.rounds; i++) {
        var x = W / 2 + 54 * (i - (v.rounds - 1) / 2);
        text(x, 143, "CO\u2082");
        out.push('<ellipse cx="' + t.f2(x) + '" cy="138" rx="24" ry="14" style="fill:none;stroke:' + GREY + ';stroke-width:1.2;stroke-dasharray:4 3"/>');
      }
      text(W / 2, 176, v.rounds ? (vi ? "đã rời đi, mỗi vòng một phân tử" : "gone, one in each round") : (vi ? "chưa có gì rời đi" : "nothing has left yet"));
      return out.join("");
    },
  };
})());

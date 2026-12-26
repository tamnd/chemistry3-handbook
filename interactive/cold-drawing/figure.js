/* F6, chapter 13: a thread is pulled to four times its length. The volume stays the same, and so does the length of each chain; only the
   directions of the steps in a chain turn towards the pull. */
chbFigure("cold-drawing", (function () {
  var BROWN = "#9A5B2A", VIOLET = "#7C3AED", ORANGE = "#B45309", GREY = "#6B7280", ROWS = 6, N = 40, STEP = 5.2;
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  /* Chain k at the length f: equal steps, first folded to and fro and then nearly straight. The place of its middle moves with the thread. */
  function chain(k, f, wide, high) {
    var s = (f - 1) / 3, row = k % ROWS, side = k < ROWS ? -1 : 1, x = 0, y = 0, pts = [[0, 0]], i, h, lo = [0, 0], hi = [0, 0], cx, cy, inX, inY,
      fold = 2.2 * Math.pow(1 - s, 0.6), turn = (1 - s) * (1 - s) * 1.4 * Math.sin(2.4 * k + 0.5);
    for (i = 0; i < N; i++) {
      h = turn + fold * (Math.sin(0.39 * i + 1.9 * k) + 0.3 * Math.sin(0.23 * i + 0.8 * k)) + s * 0.35 * Math.sin(1.1 * i);
      x += STEP * Math.cos(h); y += STEP * Math.sin(h);
      pts.push([x, y]);
      lo = [Math.min(lo[0], x), Math.min(lo[1], y)]; hi = [Math.max(hi[0], x), Math.max(hi[1], y)];
    }
    cx = 270 + side * wide * 0.247 + s * 8 * (row % 2 ? 1 : -1) + (1 - s) * 0.22 * wide * Math.sin(1.9 * k); cy = 132 + (row - 2.5) * (high - 10) / ROWS;
    inX = Math.max(0, (wide - 6 - (hi[0] - lo[0])) / 2); inY = Math.max(0, (high - 6 - (hi[1] - lo[1])) / 2);
    cx = Math.max(270 - inX, Math.min(270 + inX, cx)); cy = Math.max(132 - inY, Math.min(132 + inY, cy));
    return pts.map(function (p) { return [cx + p[0] - (lo[0] + hi[0]) / 2, cy + p[1] - (lo[1] + hi[1]) / 2]; });
  }
  return {
    view: "0 0 540 290",
    model: function (v) {
      return { cross: 100 / v.pull, chains: 2 * ROWS, say: v.pull < 1.5 ? "start" : v.pull < 3.5 ? "turn" : "done" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="540" height="290"/>'], wide = 110 * v.pull, high = 150 / Math.sqrt(v.pull), s = (v.pull - 1) / 3, k, i, y, x;
      function text(x, y, words, bold) { out.push('<text class="lab" style="font-size:13px' + (bold ? ";font-weight:bold" : "") + '" text-anchor="middle" x="' + x + '" y="' + y + '">' + words + "</text>"); }
      out.push('<rect x="' + (270 - wide / 2).toFixed(1) + '" y="' + (132 - high / 2).toFixed(1) + '" width="' + wide.toFixed(1) + '" height="' + high.toFixed(1) + '" rx="3" fill="' + BROWN + '" fill-opacity="0.08" stroke-width="1.2" ' + ink("stroke", GREY) + "/>");
      if (s > 0.8) {
        for (k = 0; k < ROWS - 1; k++) {
          y = 132 + (k - 2) * (high - 10) / ROWS;
          for (i = 0; i < 26; i++) {
            x = 270 - wide * 0.45 + wide * 0.9 * (i + 0.5 * (k % 2)) / 26;
            out.push('<line x1="' + x.toFixed(1) + '" x2="' + x.toFixed(1) + '" y1="' + (y - 3).toFixed(1) + '" y2="' + (y + 3).toFixed(1) + '" stroke-width="1.3" stroke-dasharray="1.5 1.5" opacity="' + ((s - 0.7) / 0.3).toFixed(2) + '" ' + ink("stroke", GREY) + "/>");
          }
        }
      }
      for (k = 0; k < 2 * ROWS; k++) {
        out.push('<path fill="none" stroke-width="' + (k === 8 ? 2.8 : 1.6) + '" stroke-linejoin="round" ' + ink("stroke", k === 8 ? VIOLET : BROWN) + ' d="M' + chain(k, v.pull, wide, high).map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("L") + '"/>');
      }
      [-1, 1].forEach(function (d) {
        var a = 270 + d * (wide / 2 + 8), b = a + d * (v.pull > 1 ? 24 : 0);
        if (b !== a) { out.push('<path fill="none" stroke-width="2.4" ' + ink("stroke", ORANGE) + ' d="M' + a + " 132L" + b + " 132M" + (b - 7 * d) + " 126L" + b + " 132L" + (b - 7 * d) + ' 138"/>'); }
      });
      text(270, 28, vi ? "Mười hai mạch trong một mẩu sợi. Hãy theo dõi mạch màu tím." : "Twelve chains in a piece of thread. Follow the violet one.", true);
      text(270, 246, (vi ? "chiều dài: gấp " + v.pull.toFixed(2).replace(".", ",") + " lần" : "length: " + v.pull.toFixed(2) + " times"));
      text(270, 268, vi ? "mỗi mạch vẫn dài như cũ, chỉ hướng của nó thay đổi" : "each chain is as long as before, and only its direction changes");
      return out.join("");
    }
  };
})());

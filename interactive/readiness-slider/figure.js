/* O2, chapter 1: what stands on the two sides of C=O, and its three bars. The still twin with the same ranks is
   figs/O2/o2-01-readiness-slider.py. The ranks are a judgement and no measurement. */
chbFigure("readiness-slider", (function () {
  var W = 420, H = 190, U = 46, S3 = Math.sin(Math.PI / 3), RED = "#C30503";
  // the left neighbour, the right neighbour, the colour of its letters, and the ranks of crowd, push and pull
  var CH3 = "CH\u2083", PAIRS = [
    { left: "H", right: "H", ink: "", rank: [0, 0, 0], say: "h-h" },
    { left: CH3, right: "H", ink: "", rank: [1, 0.5, 0], say: "c-h" },
    { left: CH3, right: CH3, ink: "", rank: [2, 1, 0], say: "c-c" },
    { left: CH3, right: "OCH\u2083", ink: RED, rank: [2, 2, 1.5], say: "c-o" },
    { left: CH3, right: "NH\u2082", ink: "#0353C9", rank: [2, 2.5, 1], say: "c-n" },
    { left: CH3, right: "SCH\u2083", ink: "#7A6A1E", rank: [2, 1.5, 1], say: "c-s" },
    { left: CH3, right: "Cl", ink: "#2F7D4C", rank: [2, 0.5, 3], say: "c-cl" },
    { left: CH3, right: "O\u207b", ink: RED, rank: [2, 3, 0.5], say: "c-ion" }];
  var BARS = [["crowd", "chen chúc", "#6B7280"], ["push", "đẩy", "#1D4ED8"], ["pull", "hút", "#B45309"]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var one = PAIRS[v.pair - 1];
      return { crowd: one.rank[0], push: one.rank[1], pull: one.rank[2], say: one.say };
    },
    draw: function (v, m, t) {
      var one = PAIRS[v.pair - 1], vi = t.lang === "vi" ? 1 : 0, cx = 98, cy = 98, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function line(x1, y1, x2, y2) {
        out.push('<line stroke="currentColor" stroke-width="1.8" stroke-linecap="round" x1="' + t.f2(x1) + '" y1="' + t.f2(y1) + '" x2="' + t.f2(x2) + '" y2="' + t.f2(y2) + '"/>');
      }
      function text(x, y, s, hex, anchor) {
        out.push('<text class="lab" text-anchor="' + anchor + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" ' +
          (hex ? ink("fill", hex).replace('style="', 'style="font-size:17px;') : 'style="font-size:17px"') + ">" + s + "</text>");
      }
      var dx = U * S3, dy = U / 2;
      line(cx - 3, cy, cx - 3, cy - U + 12);
      line(cx + 3, cy, cx + 3, cy - U + 12);
      line(cx, cy, cx - dx + 9, cy + dy - 5);
      line(cx, cy, cx + dx - 9, cy + dy - 5);
      text(cx, cy - U + 5, "O", RED, "middle");
      text(cx - dx + 6, cy + dy + 7, one.left, "", "end");
      text(cx + dx - 6, cy + dy + 7, one.right, one.ink, "start");
      var x0 = 262, step = 42;
      BARS.forEach(function (b, k) {
        var y = 40 + 36 * k;
        out.push('<text class="lab" text-anchor="end" x="' + (x0 - 9) + '" y="' + (y + 5) + '" style="font-size:14px">' + b[vi] + "</text>");
        out.push('<rect class="axis" x="' + x0 + '" y="' + (y - 8) + '" width="' + 3 * step + '" height="16" rx="2"/>');
        if (one.rank[k]) out.push('<rect x="' + x0 + '" y="' + (y - 8) + '" width="' + t.f2(step * one.rank[k]) + '" height="16" rx="2" fill="' + b[2] + '" fill-opacity="0.7"/>');
      });
      for (var n = 0; n < 4; n++) {
        out.push('<line class="tick" x1="' + (x0 + step * n) + '" y1="132" x2="' + (x0 + step * n) + '" y2="137"/>');
        out.push('<text class="lab" text-anchor="middle" x="' + (x0 + step * n) + '" y="152" style="font-size:13px">' + n + "</text>");
      }
      return out.join("");
    },
  };
})());

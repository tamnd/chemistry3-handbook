/* A1, chapter 9: 72 pairs of ions, shared by 1 to 36 crystals. A cut through each crystal is drawn, with an ion on each place. The numbers of crystals are chosen for the
   picture and not computed from a speed. The still picture is figs/A1/a1-09-seeds-or-growth.py. */
chbFigure("slow-or-fast", (function () {
  var W = 420, H = 222, A = 13.4, CL = "#1D4ED8", AG = "#B45309";
  // crystals, across, down, and the columns and rows of the picture
  var WAYS = [[1, 12, 12, 1, 1], [2, 9, 8, 2, 1], [4, 6, 6, 2, 2], [6, 6, 4, 3, 2], [12, 4, 3, 4, 3], [18, 4, 2, 6, 3], [36, 2, 2, 9, 4]];
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '"' + (more || "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function rect(x, y, w, h, more) {
    return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" ' + more + "/>";
  }

  function dice(k) { var s = Math.sin(k * 91.7 + 3.1) * 43758.5453; return s - Math.floor(s) - 0.5; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = WAYS[v.k - 1], ions = w[1] * w[2], inner = Math.max(0, w[1] - 2) * Math.max(0, w[2] - 2);
      return { n: w[0], pairs: ions / 2, edge: 100 * (ions - inner) / ions, say: v.k <= 2 ? "few" : v.k >= 6 ? "many" : "between" };
    },
    draw: function (v, m, t) {
      var w = WAYS[v.k - 1], cw = (W - 20) / w[3], ch = (H - 20) / w[4], out = [rect(0, 0, W, H, 'class="bg"'), rect(6, 6, W - 12, H - 12, 'fill="#1D4ED8" fill-opacity="0.07"')], n, i, j;
      for (n = 0; n < w[0]; n++) {
        var wide = A * w[1], high = A * w[2], col = n % w[3], row = Math.floor(n / w[3]);
        var x = 10 + (col + 0.5) * cw + dice(n) * Math.max(0, cw - wide - 8), y = 10 + (row + 0.5) * ch + dice(n + 50) * Math.max(0, ch - high - 8);
        out.push(rect(x - wide / 2 - 1.5, y - high / 2 - 1.5, wide + 3, high + 3, 'fill="#F8FAFC" stroke="#64748B" stroke-width="0.9"'));
        for (i = 0; i < w[1]; i++) {
          for (j = 0; j < w[2]; j++) {
            var cl = (i + j + n) % 2 === 0;
            out.push('<circle cx="' + t.f2(x - wide / 2 + A * (i + 0.5)) + '" cy="' + t.f2(y - high / 2 + A * (j + 0.5)) + '" r="' + (cl ? 6.3 : 4.5) + '" fill="' + (cl ? CL : AG) + '" fill-opacity="0.8"/>');
          }
        }
      }
      return out.join("");
    },
  };
})());

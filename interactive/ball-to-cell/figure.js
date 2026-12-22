/* F3, chapter 13: a zoom from the ball of silicon to one cell of its crystal; see figure.yaml. The point that stays in the middle
   lies on the edge of the ball at first and moves 1.6 nm into the crystal at the end. */
chbFigure("ball-to-cell", (function () {
  var W = 400, H = 300, WIDE = 93.72372e6, EDGE = 0.5430996, SKIN = 2, READ = "#4C7391", MINE = "#B3471B", OXIDE = "#8A5A00";
  var CELL = [[0, 0], [0.5, 0.5], [0.5, 0], [0, 0.5], [0.25, 0.25], [0.75, 0.75], [0.25, 0.75], [0.75, 0.25]];
  function mix(hex, part) { return "color-mix(in srgb, " + hex + " " + part + "%, var(--ink, #1a1a1a))"; }
  function box(x, y, w, h, style) {
    return '<rect x="' + x.toFixed(2) + '" y="' + y.toFixed(2) + '" width="' + w.toFixed(2) + '" height="' + h.toFixed(2) + '" style="' + style + '"/>';
  }
  function width(nm) { return nm >= 1e6 ? [nm / 1e6, "mm"] : nm >= 1e3 ? [nm / 1e3, "µm"] : [nm, "nm"]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { balls: WIDE * Math.pow(10, v.z) / 1e9, say: v.z < 1.5 ? "ball" : v.z < 5.5 ? "edge" : v.z < 7.3 ? "skin" : "cells" };
    },
    draw: function (v, m, t) {
      var nm = 200e6 / Math.pow(10, v.z), s = W / nm, grey = "fill:" + mix("#8A97A8", 85), out, r = s * WIDE / 2, deep, top, w, bar, k, i, j;
      out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      /* the surface is at the middle of the picture; for the last steps the eye goes into the crystal */
      deep = 5.6 * Math.max(0, Math.min(1, (v.z - 6.6) / 1.2));
      top = H / 2 - deep * s;
      if (r < 3000) {
        k = v.z < 1 ? (1 - v.z) * (r - 0) : 0;
        out += '<circle cx="' + W / 2 + '" cy="' + t.f2(H / 2 + r - k) + '" r="' + t.f2(r) + '" style="' + grey + ";stroke:" + mix(READ, 80) + '"/>';
      } else {
        out += box(0, Math.max(top, 0), W, H - Math.max(top, 0), grey);
      }
      if (r >= 3000 && SKIN * s > 0.4 && top + SKIN * s > 0) out += box(0, top, W, SKIN * s, "fill:" + mix(OXIDE, 85));
      if (EDGE * s > 14) {
        w = EDGE * s;
        var x0 = W / 2 - w / 2 - w * Math.ceil(W / 2 / w), y0 = top + SKIN * s + 0.2 * w, a = Math.min(1, (w - 14) / 30);
        for (i = 0; x0 + i * w < W; i++) {
          for (j = 0; y0 + j * w < H; j++) {
            if (y0 + (j + 1) * w < 0) continue;
            CELL.forEach(function (p) {
              out += '<circle cx="' + t.f2(x0 + (i + p[0] + 0.125) * w) + '" cy="' + t.f2(y0 + (j + p[1] + 0.125) * w) + '" r="' + t.f2(0.06 * w) + '" style="fill:' +
                mix(READ, 35) + ";fill-opacity:" + t.f2(a) + '"/>';
            });
          }
        }
        i = Math.ceil(W / 2 / w); j = Math.max(1, Math.round((H / 2 - y0) / w - 0.5));
        out += '<rect x="' + t.f2(x0 + i * w) + '" y="' + t.f2(y0 + j * w) + '" width="' + t.f2(w) + '" height="' + t.f2(w) + '" style="fill:none;stroke-width:2;stroke:' + mix(MINE, 90) + '"/>';
      }
      w = width(nm);
      bar = W - 40;
      out += '<line class="ref" x1="20" y1="' + (H - 12) + '" x2="' + (W - 20) + '" y2="' + (H - 12) + '"/>';
      out += '<rect class="bg" x="' + (W / 2 - 44) + '" y="' + (H - 24) + '" width="88" height="22"/>';
      return out + '<text class="lab" x="' + W / 2 + '" y="' + (H - 8) + '" text-anchor="middle">' + t.num(w[0] * bar / W, w[0] >= 100 ? 0 : w[0] >= 10 ? 1 : 2) + " " + w[1] + "</text>";
    },
  };
})());

/* M3, chapter 12: two solids side by side and in a row, under the same pull. Computed, see figure.yaml. */
chbFigure("ply-side-or-row", (function () {
  var W = 440, H = 320, GREY = "#4B5563", SOFT = "#15803D", PULL = "#1D4ED8", LONG = 120, BASE = 226, STRETCH = 44;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function box(x, top, w, h, hex) { return '<rect x="' + x.toFixed(1) + '" y="' + top.toFixed(1) + '" width="' + w + '" height="' + h.toFixed(1) + '" fill="' + hex + '" fill-opacity="0.4" stroke-width="1.4" ' + ink("stroke", hex) + "/>"; }
  function arrow(x, y, up, wide) {
    var s = up ? -1 : 1, e = y + s * 26, a = 3 + wide;
    return '<path fill="none" stroke-width="' + wide.toFixed(1) + '" ' + ink("stroke", PULL) + ' d="M' + x + " " + y.toFixed(1) + "V" + (e - s * a).toFixed(1) + '"/><path ' + ink("fill", PULL) + ' d="M' + (x - a) + " " + (e - s * a).toFixed(1) + "H" + (x + a) + "L" + x + " " + (e + s * 2).toFixed(1) + 'Z"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = v.times;
      return { side: (1 + r) / 2, row: 2 * r / (1 + r), load: 100 * r / (1 + r), say: r === 1 ? "same" : r <= 20 ? "split" : "ceiling" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], r = v.times, long, soft, top;
      function words(x, y, s) { out.push('<text class="lab" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"); }
      words(110, 24, vi ? "xếp cạnh nhau" : "side by side");
      words(330, 24, vi ? "xếp nối tiếp" : "in a row");
      out.push('<line class="grid" x1="220" y1="14" x2="220" y2="306"/>');
      [[36, 124], [256, 344]].forEach(function (x, k) {
        out.push('<line class="axis" stroke-dasharray="4 4" x1="' + (x[0] - 8) + '" y1="' + (BASE - LONG) + '" x2="' + (x[1] + 68) + '" y2="' + (BASE - LONG) + '"/>');
        words(x[0] + 26, BASE + 20, vi ? "trước" : "before");
        if (k === 0) {
          out.push(box(x[0], BASE - LONG, 26, LONG, GREY) + box(x[0] + 26, BASE - LONG, 26, LONG, SOFT));
          long = LONG + STRETCH / m.side;
          out.push(box(x[1], BASE - long, 26, long, GREY) + box(x[1] + 26, BASE - long, 26, long, SOFT));
          out.push(arrow(x[1] + 13, BASE - long - 2, true, 1 + 6 * m.load / 100) + arrow(x[1] + 39, BASE - long - 2, true, 1 + 6 * (1 - m.load / 100)));
          out.push(arrow(x[1] + 13, BASE + 2, false, 1 + 6 * m.load / 100) + arrow(x[1] + 39, BASE + 2, false, 1 + 6 * (1 - m.load / 100)));
        } else {
          out.push(box(x[0], BASE - LONG / 2, 52, LONG / 2, SOFT) + box(x[0], BASE - LONG, 52, LONG / 2, GREY));
          soft = LONG / 2 + STRETCH / 2;
          top = LONG / 2 + STRETCH / 2 / r;
          out.push(box(x[1], BASE - soft, 52, soft, SOFT) + box(x[1], BASE - soft - top, 52, top, GREY));
          out.push(arrow(x[1] + 26, BASE - soft - top - 2, true, 7) + arrow(x[1] + 26, BASE + 2, false, 7));
        }
      });
      words(110, 292, (vi ? "gấp " : "") + t.num(m.side, 1) + (vi ? " lần phần mềm" : " times the soft one"));
      words(330, 292, (vi ? "gấp " : "") + t.num(m.row, 2) + (vi ? " lần phần mềm" : " times the soft one"));
      return out.join("");
    },
  };
})());

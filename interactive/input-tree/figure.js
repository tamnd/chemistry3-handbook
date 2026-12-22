/* F3, chapter 5: the inputs of the density as a tree. Twig by twig appears, with its size in the budget of the chapter.
   The still picture is figs/F3/f3-05-input-tree.py. */
chbFigure("input-tree", (function () {
  var W = 400, H = 262, READ = "#4C7391", MEAN = "#B3471B", SPREAD = "#5B3E8C";
  var TWIGS = [
    { y: 28, b: 0, u: 0.06, say: "zero", en: "zero of the scale", vi: "điểm không của cân" },
    { y: 54, b: 0, u: 1.15, say: "factor", en: "factor of the scale", vi: "hệ số của cân" },
    { y: 80, b: 0, u: 0.06, say: "steps", en: "steps of the display", vi: "bước của số hiện" },
    { y: 106, b: 0, u: 0, say: "air", en: "push of the air", vi: "sức đẩy của không khí" },
    { y: 140, b: 1, u: 2.31, say: "marks", en: "place of the marks", vi: "vị trí các vạch" },
    { y: 166, b: 1, u: 0.43, say: "hand", en: "hand at the line", vi: "tay dừng ở vạch" },
    { y: 192, b: 1, u: 0, say: "bubble", en: "bubble at the plunger", vi: "bọt khí ở pit tông" },
    { y: 228, b: 2, u: 0.04, say: "temperature", en: "water not at 20 °C", vi: "nước không ở 20 °C" },
  ];
  var BRANCH = [{ y: 67, en: "mass", vi: "khối lượng" }, { y: 166, en: "volume", vi: "thể tích" }, { y: 228, en: "temperature", vi: "nhiệt độ" }];

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function way(x1, y1, x2, y2, colour, w) {
    var xm = (x1 + x2) / 2;
    return '<path fill="none" d="M' + x1 + " " + y1 + "H" + xm + "V" + y2 + "H" + x2 + '" style="' + ink("stroke", colour) + '" stroke-width="' + w + '"/>';
  }
  function box(x, y, w, s, colour) {
    return '<rect class="bg" x="' + x + '" y="' + (y - 13) + '" width="' + w + '" height="26" rx="5" style="' + ink("stroke", colour) + '" stroke-width="1.4"/>' +
      '<text class="lab" x="' + (x + w / 2) + '" y="' + (y + 4) + '" text-anchor="middle" style="' + ink("fill", colour) + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = TWIGS[Math.max(1, Math.min(8, Math.round(v.twig))) - 1];
      return { size: q.u, say: q.say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", now = Math.round(v.twig);
      TWIGS.forEach(function (q, i) {
        if (i >= now) return;
        var on = i === now - 1, c = on ? MEAN : READ;
        out.push(way(214, BRANCH[q.b].y, 250, q.y, c, on ? 2.4 : 1.1));
        out.push('<text class="lab" x="255" y="' + (q.y + 4) + '" text-anchor="start"' + (on ? ' style="' + ink("fill", MEAN) + '"' : "") + ">" + (vi ? q.vi : q.en) + "</text>");
      });
      BRANCH.forEach(function (b, i) {
        if (i > TWIGS[now - 1].b) return;
        out.push(way(100, 140, 124, b.y, READ, 1.6));
        out.push(box(124, b.y, 90, vi ? b.vi : b.en, READ));
      });
      out.push(box(2, 140, 98, vi ? "khối lượng riêng" : "density", SPREAD));
      return out.join("");
    },
  };
})());

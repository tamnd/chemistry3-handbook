/* T1, chapter 4: the feed as a square, cut at the conversion and at the selectivity; see figure.yaml. */
chbFigure("rxb-x-s-y-slider", (function () {
  var W = 440, H = 262, X = 58, Y = 218, A = 190, GREEN = "#4D7C0F", BAD = "#8F5B00", GREY = "#6B7280";
  function box(x, y, w, h, colour, o, t) { return '<rect x="' + t.f2(x) + '" y="' + t.f2(y) + '" width="' + t.f2(w) + '" height="' + t.f2(h) + '" fill="' + colour + '" fill-opacity="' + o + '"/>'; }
  function text(x, y, s, side) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.x / 100, s = v.s / 100;
      return { y: 100 * x * s, lost: 100 * x * (1 - s), left: 100 * (1 - x),
        say: v.x === 0 ? "nothing" : v.s === 100 ? "equal" : v.s === 0 ? "waste" : v.s < 50 ? "most" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", w = A * v.x / 100, h = A * v.s / 100, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += box(X + w, Y - A, A - w, A, GREY, 0.14, t) + box(X, Y - A, w, A - h, BAD, 0.42, t) + box(X, Y - h, w, h, GREEN, 0.5, t);
      out += '<line class="axis" x1="' + t.f2(X + w) + '" x2="' + t.f2(X + w) + '" y1="' + (Y - A) + '" y2="' + Y + '" style="stroke-width:1.6"/>';
      out += '<line class="axis" x1="' + X + '" x2="' + t.f2(X + w) + '" y1="' + t.f2(Y - h) + '" y2="' + t.f2(Y - h) + '" style="stroke-width:1.6"/>';
      out += '<rect class="axis" x="' + X + '" y="' + (Y - A) + '" width="' + A + '" height="' + A + '" style="fill:none;stroke-width:1.8"/>';
      out += text(X + w / 2, Y + 18, "X = " + t.num(v.x / 100, 2)) + text(X - 4, Y - h / 2 + 4, "S = " + t.num(v.s / 100, 2), "end");
      [[GREEN, 0.5, vi ? "hiệu suất" : "the yield", m.y], [BAD, 0.42, vi ? "mất đi" : "lost", m.lost], [GREY, 0.14, vi ? "đi qua, không đổi" : "came through", m.left]].forEach(function (r, k) {
        var y = 78 + 44 * k;
        out += box(272, y - 11, 14, 14, r[0], r[1], t) + '<rect x="272" y="' + (y - 11) + '" width="14" height="14" fill="none" stroke="' + r[0] + '" stroke-width="1"/>';
        out += text(294, y, r[2], "start") + text(294, y + 16, t.num(r[3], 1) + (vi ? "%" : " %"), "start");
      });
      out += text(272, 44, vi ? "100 phần đi vào" : "100 parts went in", "start");
      return out;
    },
  };
})());

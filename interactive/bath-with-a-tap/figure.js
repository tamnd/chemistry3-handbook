/* I1, chapter 14: a bath with a tap and a drain that has come to rest; see figure.yaml. What runs out grows with the height of the water. The still picture is
   bath-with-a-tap in figs/I1/i1-14-where-atoms-go.py. */
chbFigure("bath-with-a-tap", (function () {
  var W = 460, H = 210, LEFT = 60, RIGHT = 250, BASE = 172, PER = 2.1;
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function run(x, y0, y1, w) { return '<path d="M' + x + " " + y0 + "V" + y1 + '" fill="none" stroke="#1D4ED8" stroke-width="' + w + '"/>'; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var litres = 10 * v.tap / v.drain;
      return { litres: litres, stay: litres / v.tap, say: v.drain > 1 ? "wide" : v.drain < 1 ? "narrow" : v.tap === 1 ? "start" : "tap" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", top = BASE - PER * m.litres, first = BASE - PER * 10, mid = (LEFT + RIGHT) / 2, d = 5 * v.drain, out = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + LEFT + '" y="' + t.f2(top) + '" width="' + (RIGHT - LEFT) + '" height="' + t.f2(PER * m.litres) + '" fill="#7FB6E6" fill-opacity="0.55"/>');
      out.push('<rect x="' + t.f2(mid - d) + '" y="' + BASE + '" width="' + t.f2(2 * d) + '" height="14" fill="#7FB6E6" fill-opacity="0.55"/>');
      out.push('<path class="glass" d="M' + LEFT + " 34V" + BASE + "H" + t.f2(mid - d) + "v14M" + t.f2(mid + d) + " " + (BASE + 14) + "v-14H" + RIGHT + 'V34"/>');
      out.push('<path class="line" d="M30 16H96V26" stroke-width="5"/>');
      out.push(run(96, 28, t.f2(top), 1.6 * v.tap), run(mid, BASE + 14, H - 6, 1.6 * v.tap));
      out.push('<path class="ref" d="M' + LEFT + " " + first + "H" + (RIGHT + 12) + '"/>', text("lab", RIGHT + 16, first + 4, vi ? "lúc đầu: 10 L" : "at first: 10 L", "start"));
      out.push(text("num", 108, 24, t.num(v.tap, 1) + (vi ? " L mỗi phút" : " L a minute"), "start"));
      if (m.litres >= 8) out.push(text("num", mid + 34, BASE - 7, t.num(m.litres, 1) + " L"));
      else out.push(text("num", mid + 34, t.f2(top - 5), t.num(m.litres, 1) + " L"));
      out.push(text("lab", 366, 62, vi ? "một lít ở lại" : "a litre stays"), text("num", 366, 82, t.num(m.stay, 1) + (vi ? " phút" : " min")));
      return out.join("");
    },
  };
})());

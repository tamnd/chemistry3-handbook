/* A3, chapter 6: the line of zinc and one neighbour in the band of one slit, and a second line of zinc as the test; see figure.yaml. */
chbFigure("line-chooser", (function () {
  // the places in pm from the line of zinc at 213.856 nm (Method 200.7 for copper, the database of NIST for the other two)
  var NEAR = [{ en: "copper", vi: "đồng", off: -3 }, { en: "nickel", vi: "nickel", off: 2 }, { en: "iron", vi: "sắt", off: 3 }];
  var WIDE = 10, BAND = 35, X0 = 14, X1 = 232, Y0 = 186, Y1 = 34, TOP = 4, BLUE = "#1D4ED8", ORANGE = "#B45309";

  function bell(x, at) { return Math.exp(-4 * Math.LN2 * Math.pow((x - at) / WIDE, 2)); }
  function sum(x, off, s) { return bell(x, 0) + s * bell(x, off); }
  function peak(off, s) {             // the place of the highest point of the sum
    var a = Math.min(0, off), b = Math.max(0, off), k, p, q;
    for (k = 0; k < 80; k++) {
      p = a + (b - a) / 3; q = b - (b - a) / 3;
      if (sum(p, off, s) < sum(q, off, s)) a = p; else b = q;
    }
    return (a + b) / 2;
  }
  function tenth(x) { return Math.round(10 * x) / 10 + 0; }
  function PX(pm) { return X0 + (X1 - X0) * (pm + 25) / 50; }
  function PY(y) { return Y0 - (Y0 - Y1) * y / TOP; }

  return {
    view: "0 0 400 230",
    model: function (v) {
      var s = v.strength;
      return { one: tenth(1 + s), two: 1, peak: s === 0 ? 0 : tenth(peak(NEAR[v.neighbour - 1].off, s)), say: s === 0 ? "alone" : "hidden" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = NEAR[v.neighbour - 1], s = v.strength, a = [], b = [], c = [], x, out = ['<rect class="bg" x="0" y="0" width="400" height="230"/>'];
      var name = vi ? n.vi : n.en, unit = 34, base = 186;
      function dec(y) { return vi ? y.toFixed(1).replace(".", ",") : y.toFixed(1); }
      function word(px, py, anchor, w, ink) { out.push('<text class="num" x="' + t.f2(px) + '" y="' + t.f2(py) + '" text-anchor="' + anchor + '"' + (ink ? ' style="fill:' + ink + '"' : "") + ">" + w + "</text>"); }
      function bar(px, from, to, ink, dash) { out.push('<rect x="' + (px - 19) + '" y="' + t.f2(base - unit * to) + '" width="38" height="' + t.f2(unit * (to - from)) + '" fill="' + ink + '" fill-opacity="0.35" stroke="' + ink + '"' + (dash ? ' stroke-dasharray="4 2"' : "") + "/>"); }
      out.push('<rect x="' + t.f2(PX(-BAND / 2)) + '" y="' + Y1 + '" width="' + t.f2(PX(BAND / 2) - PX(-BAND / 2)) + '" height="' + (Y0 - Y1) + '" fill="#86198F" fill-opacity="0.12"/>');
      for (x = -25; x <= 25; x += 0.5) {
        a.push(t.f2(PX(x)) + " " + t.f2(PY(bell(x, 0))));
        b.push(t.f2(PX(x)) + " " + t.f2(PY(s * bell(x, n.off))));
        c.push(t.f2(PX(x)) + " " + t.f2(PY(sum(x, n.off, s))));
      }
      out.push('<path d="M' + a.join("L") + '" fill="none" stroke="' + BLUE + '" stroke-width="1.6"/>');
      if (s > 0) out.push('<path d="M' + b.join("L") + '" fill="none" stroke="' + ORANGE + '" stroke-width="1.6" stroke-dasharray="5 3"/>');
      out.push('<path d="M' + c.join("L") + '" fill="none" stroke="#111827" stroke-width="2.4"/>');
      out.push('<path class="axis" d="M' + X0 + " " + Y0 + "H" + X1 + '"/>');
      [-20, -10, 0, 10, 20].forEach(function (y) { word(PX(y), 200, "middle", y < 0 ? "−" + -y : y); });
      word((X0 + X1) / 2, 218, "middle", vi ? "cách vạch của kẽm, pm" : "distance from the line of zinc, pm");
      word((X0 + X1) / 2, 26, "middle", vi ? "dải của khe: 35 pm" : "band of the slit: 35 pm", "#86198F");
      word(X0 + 2, 50, "start", vi ? "tổng" : "sum");
      word(X0 + 2, 64, "start", vi ? "kẽm" : "zinc", BLUE);
      if (s > 0) word(X0 + 2, 78, "start", name, ORANGE);
      bar(285, 0, 1, BLUE); bar(362, 0, 1, BLUE);
      if (s > 0) bar(285, 1, 1 + s, ORANGE, true);
      word(285, base - unit * (1 + s) - 5, "middle", dec(m.one));
      word(362, base - unit - 5, "middle", dec(1));
      out.push('<path class="axis" d="M258 186H390"/>');
      word(285, 200, "middle", vi ? "213,856 nm" : "213.856 nm");
      word(362, 200, "middle", vi ? "206,200 nm" : "206.200 nm");
      word(324, 218, "middle", vi ? "hai vạch của kẽm" : "two lines of zinc");
      return out.join("");
    },
  };
})());

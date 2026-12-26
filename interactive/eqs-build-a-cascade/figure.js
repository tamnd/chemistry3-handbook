/* T2, chapter 8: pots in a row, with and without a way back, for a relative volatility of 2.5. */
chbFigure("eqs-build-a-cascade", (function () {
  var W = 440, H = 250, A = 2.5, R = 2, POT = 0.5, LOW = 176, TALL = 120, LEFT = 26, STEP = 68, WIDE = 40;

  function up(x) { return A * x / (1 + (A - 1) * x); }
  function under(y) { return y / (A - (A - 1) * y); }
  function half(z) {                                       // one pot: a half of the feed z becomes vapour
    var a = 0, b = 1, k, m;
    for (k = 0; k < 60; k++) { m = (a + b) / 2; if ((m + up(m)) / 2 > z) { b = m; } else { a = m; } }
    return up(a);
  }
  function floors(n, top) {                                // the vapours from the top floor down, and the liquid of the lowest one
    var out = [], y = top, x = 0, k;
    for (k = 0; k < n; k++) { out.unshift(y); x = under(y); y = (R * x + top) / (R + 1); }
    return [out, x];
  }
  function vapours(n, back) {
    var out = [], z = 0.5, a = POT, b = 1, k, m;
    if (!back) { for (k = 0; k < n; k++) { z = half(z); out.push(z); } return out; }
    for (k = 0; k < 60; k++) { m = (a + b) / 2; if (floors(n, m)[1] > POT) { b = m; } else { a = m; } }
    return floors(n, a)[0];
  }
  function arrow(x, y, dx) {
    var s = dx > 0 ? 1 : -1;
    return '<line class="path" x1="' + x + '" y1="' + y + '" x2="' + (x + dx) + '" y2="' + y + '"/><path class="path" fill="none" d="M' + (x + dx - 5 * s) + " " + (y - 4) + "L" + (x + dx) + " " + y + "L" + (x + dx - 5 * s) + " " + (y + 4) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var y = vapours(v.pots, v.back), top = y[v.pots - 1];
      return { purity: 100 * top, bill: v.back ? R + 1 : Math.pow(2, v.pots) - 1, say: v.back ? "back" : v.pots === 1 ? "one" : "chain" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", y = vapours(v.pots, v.back), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, h;
      out.push('<text class="lab" x="12" y="22" text-anchor="start">' + (vi ? "% chất A trong hơi của mỗi nồi" : "% of A in the vapour of each pot") + "</text>");
      out.push('<line class="ref" x1="12" y1="' + (LOW - TALL) + '" x2="428" y2="' + (LOW - TALL) + '"/><text class="num" x="428" y="' + (LOW - TALL - 5) + '" text-anchor="end">100</text>');
      for (k = 0; k < v.pots; k++) {
        x = LEFT + STEP * k;
        h = TALL * y[k];
        out.push('<rect class="fill-soft" x="' + x + '" y="' + t.f2(LOW - h) + '" width="' + WIDE + '" height="' + t.f2(h) + '"/><line class="axis" x1="' + x + '" y1="' + LOW + '" x2="' + (x + WIDE) + '" y2="' + LOW + '"/>');
        out.push('<text class="num" x="' + (x + WIDE / 2) + '" y="' + t.f2(LOW - h + 15) + '" text-anchor="middle">' + Math.round(100 * y[k]) + '</text><text class="num" x="' + (x + WIDE / 2) + '" y="' + (LOW + 15) + '" text-anchor="middle">' + (k + 1) + "</text>");
        out.push(arrow(x + WIDE + 3, LOW - 50, STEP - WIDE - 6));
        if (v.back) { out.push(arrow(x + STEP - 3, LOW - 12, WIDE - STEP + 6)); }
      }
      out.push('<text class="num" x="' + LEFT + '" y="' + (LOW + 34) + '" text-anchor="start">' + (vi ? "số của nồi" : "number of the pot") + "</text>");
      out.push('<text class="lab" x="12" y="236" text-anchor="start">' + (v.back ? (vi ? "trên: hơi đi tới; dưới: chất lỏng chảy về" : "upper arrows: vapour; lower arrows: liquid that goes back") : (vi ? "chỉ hơi đi tới, chất lỏng nằm lại" : "only the vapour goes on, the liquid stays")) + "</text>");
      return out.join("");
    },
  };
})());

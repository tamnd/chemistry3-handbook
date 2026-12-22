/* F1, chapter 2: two paper strips with the marks 1 to 10 at 10 log10(k) cm. The reader moves the lower one and picks a mark on it.
   The still picture is figs/F1/f1-02-slide-rule.py. */
chbFigure("slide-strips", (function () {
  var W = 440, H = 170, X0 = 18, CM = 20, Y = 84, T = 40;

  function mark(x, k, up, hit) {
    var y = up ? Y - 14 : Y + 14;
    return '<path class="' + (hit ? "path" : "axis") + '" d="M' + x.toFixed(2) + " " + Y + "V" + y + '"/>' +
      '<text class="num" x="' + x.toFixed(2) + '" y="' + (up ? Y - 19 : Y + 28) + '" text-anchor="middle">' + k + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = Math.pow(10, v.s / 10), p = a * v.m;
      return { factor: a, product: p, lengths: v.s + 10 * Math.log10(v.m), say: p > 10.02 ? "past" : v.s < 0.01 ? "same" : "reads" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", x1 = X0 + CM * v.s, k, xm = x1 + CM * 10 * Math.log10(v.m), xw = m.say === "past" ? Math.min(xm, W - 66) : xm;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>',
        '<rect class="box" x="' + (X0 - 10) + '" y="' + (Y - T) + '" width="' + (CM * 10 + 20) + '" height="' + T + '"/>',
        '<rect class="box" x="' + t.f2(x1 - 10) + '" y="' + Y + '" width="' + (CM * 10 + 20) + '" height="' + T + '"/>'];
      for (k = 1; k <= 10; k++) out.push(mark(X0 + CM * 10 * Math.log10(k), k, true, false), mark(x1 + CM * 10 * Math.log10(k), k, false, false));
      out.push('<path class="path" d="M' + t.f2(xm) + " " + (Y - T - 14) + "V" + (Y - T) + "M" + t.f2(xm) + " " + (Y - 15) + "V" + (Y + 15) + "M" + t.f2(xm) + " " + (Y + T) + "V" + (Y + T + 14) + '"/>',
        '<text class="lab" x="' + t.f2(xw) + '" y="' + (Y - T - 20) + '" text-anchor="middle">' +
          (m.say === "past" ? (vi ? "ngoài thước trên" : "past the upper strip") : t.num(m.product, 2)) + "</text>",
        '<text class="lab" x="' + t.f2(xm) + '" y="' + (Y + T + 30) + '" text-anchor="middle">' + t.num(v.m, 1) + "</text>");
      return out.join("");
    },
  };
})());

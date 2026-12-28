/* T2, chapter 11: a few seeds take all the sugar, so the final width is the width of the seed times the cube root of 1/share. */
chbFigure("scd-seeds-and-size", (function () {
  var W = 440, H = 260, FOOT = 206, MM = 52, RHO = 1590;

  function ball(x, mm, cls) {
    var r = MM * mm / 2;
    return '<circle class="' + cls + '" cx="' + x + '" cy="' + (FOOT - r).toFixed(2) + '" r="' + r.toFixed(2) + '" stroke="currentColor" stroke-width="0.8"/>';
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var share = Math.pow(10, v.tens), times = Math.pow(share, -1 / 3), width = v.seed * times;
      return {
        grams: 1000 * share, times: times, width: width,
        count: 1e-3 / (RHO * Math.PI / 6 * Math.pow(width * 1e-3, 3)),
        say: width < 0.3 ? "fine" : width < 1 ? "table" : "coarse",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<line class="axis" x1="20" y1="' + FOOT + '" x2="' + (W - 20) + '" y2="' + FOOT + '"/>');
      out.push(ball(80, v.seed, "fill-a"), ball(290, m.width, "fill-soft"), ball(290, v.seed, "fill-a"));
      out.push('<text class="lab" x="80" y="' + (FOOT + 18) + '" text-anchor="middle">' + (vi ? "mầm" : "a seed") + "</text>");
      out.push('<text class="num" x="80" y="' + (FOOT + 34) + '" text-anchor="middle">' + t.f2(v.seed) + " mm</text>");
      out.push('<text class="lab" x="290" y="' + (FOOT + 18) + '" text-anchor="middle">' + (vi ? "tinh thể lúc cuối" : "the crystal at the end") + "</text>");
      out.push('<text class="num" x="290" y="' + (FOOT + 34) + '" text-anchor="middle">' + t.f2(m.width) + " mm</text>");
      out.push('<line class="axis" x1="24" y1="38" x2="' + (24 + MM) + '" y2="38"/><line class="axis" x1="24" y1="34" x2="24" y2="42"/>');
      out.push('<line class="axis" x1="' + (24 + MM) + '" y1="34" x2="' + (24 + MM) + '" y2="42"/>');
      out.push('<text class="num" x="' + (24 + MM / 2) + '" y="28" text-anchor="middle">1 mm</text>');
      return decimals(out.join(""), t);
    },
  };
})());

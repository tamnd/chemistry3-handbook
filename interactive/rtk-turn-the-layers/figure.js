/* T4, chapter 14: 10,000 dangers meet a row of layers. The upper line has the dangers that each layer meets on its own, the lower line the ones with a common cause. */
chbFigure("rtk-turn-the-layers", (function () {
  var W = 440, H = 214, FIRST = 94, STEP = 56, UP = 70, LOW = 140, HOME = 392;

  function comma(x, vi) { return vi ? x.replace(".", ",") : x; }
  function many(x, vi) {
    if (x <= 0) return "0";
    if (x >= 9.95) return String(Math.round(x)).replace(vi ? /(\d\d)(\d{3})$/ : /(\d)(\d{3})$/, vi ? "$1\u202f$2" : "$1,$2");
    if (x >= 0.995) return comma(x.toFixed(1).replace(/\.0$/, ""), vi);
    return comma(x.toPrecision(1), vi);
  }
  function slice(x, holeUp, holeLow) {
    return '<path class="fill-soft" d="M' + (x - 9) + " 176L" + (x + 9) + " 166L" + (x + 9) + " 32L" + (x - 9) + ' 42Z"/>'
      + '<path class="line" d="M' + (x - 9) + " 176L" + (x + 9) + " 166L" + (x + 9) + " 32L" + (x - 9) + ' 42Z"/>'
      + [holeUp ? UP : 0, holeLow ? LOW : 0].filter(Boolean).map(function (y) { return '<ellipse class="bg" cx="' + x + '" cy="' + y + '" rx="4.5" ry="7"/><ellipse class="line" cx="' + x + '" cy="' + y + '" rx="4.5" ry="7"/>'; }).join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = v.fail / 100, c = v.common / 100, one = 10000 * (1 - c) * Math.pow(p, v.layers), all = 10000 * c;
      return { through: one + all, alone: 10000 * Math.pow(p, v.layers), say: v.common === 0 ? "free" : all > one ? "common" : "few" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", p = v.fail / 100, c = v.common / 100, out = [], i, x, n;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<line class="grid" x1="20" y1="177" x2="426" y2="177"/>');
      for (i = 0; i < v.layers; i++) out.push(slice(FIRST + STEP * i, true, v.common > 0));
      out.push('<line class="line" x1="24" y1="' + UP + '" x2="' + (HOME - 22) + '" y2="' + UP + '"/>');
      if (v.common > 0) out.push('<line class="path" x1="24" y1="' + LOW + '" x2="' + (HOME - 22) + '" y2="' + LOW + '"/>');
      for (i = 0; i <= v.layers; i++) {
        x = i === v.layers ? (FIRST + STEP * (i - 1) + HOME - 22) / 2 + 4 : i ? FIRST + STEP * (i - 0.5) : 55;
        if (i === v.layers && i < 5) x = FIRST + STEP * (i - 0.5);
        n = 10000 * (1 - c) * Math.pow(p, i);
        out.push('<text class="lab" x="' + t.f2(x) + '" y="' + (UP - 9) + '" text-anchor="middle">' + many(n, vi) + "</text>");
        if (v.common > 0) out.push('<text class="lab" x="' + t.f2(x) + '" y="' + (LOW - 9) + '" text-anchor="middle">' + many(10000 * c, vi) + "</text>");
      }
      out.push('<path class="fill-a" d="M' + (HOME - 17) + " 177V60L" + (HOME + 7) + " 36L" + (HOME + 31) + ' 60V177Z"/>');
      out.push('<text class="lab" x="24" y="18">' + (vi ? "số mối nguy còn lại sau mỗi lớp" : "dangers that are left after each layer") + "</text>");
      if (v.common > 0) out.push('<text class="lab" x="24" y="201">' + (vi ? "đường dưới: một nguyên nhân làm hỏng mọi lớp" : "lower line: one cause that opens all the layers") + "</text>");
      return out.join("");
    },
  };
})());

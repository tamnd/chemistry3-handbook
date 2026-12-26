/* T2, chapter 6: four steps from the flow in a polished pipe to the pressure that it takes, with the way through the chart. */
chbFigure("pum-walk-through-the-chart", (function () {
  var W = 440, H = 290, D = 0.015, LONG = 30, RHO = 998.2, ETA = 1.0016e-3;
  var L = 262, R = 416, FOOT = 236, TOP = 48;

  function lg(x) { return Math.log(x) / Math.LN10; }
  function px(re) { return L + (R - L) * (lg(re) - 3) / 2; }                 /* Re from 1000 to 100 000 */
  function py(f) { return FOOT - (FOOT - TOP) * (lg(f) + 2); }               /* the factor from 0.01 to 0.1 */
  function factor(re) {
    var f = 0.02, k;
    for (k = 0; k < 60; k++) { f = Math.pow(2 * lg(re * Math.sqrt(f) / 2.51), -2); }
    return f;
  }
  function chain(v) {
    var u = 4 * v.flow / 1000 / Math.PI / D / D, re = RHO * u * D / ETA, f = factor(re);
    return { u: u, re: re, f: f, bar: f * LONG / D * RHO * u * u / 2 / 1e5 };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = chain(v);
      return { speed: a.u, bar: a.bar, say: "s" + v.step };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", a = chain(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, y, line = "", re;
      var names = vi ? ["1 tốc độ", "2 số Reynolds", "3 hệ số ma sát", "4 áp suất"] : ["1 speed", "2 Reynolds number", "3 friction factor", "4 pressure"];
      var values = [t.num(a.u, 2) + " m/s", t.num(Math.round(a.re / 100) * 100, 0), t.num(a.f, 3), t.num(a.bar, 2) + " bar"];
      for (i = 0; i < 4; i++) {
        y = 34 + 58 * i;
        out.push('<rect class="' + (i + 1 === v.step ? "soft" : "box") + '" x="10" y="' + y + '" width="196" height="34" rx="4"/>');
        out.push('<text class="lab" x="18" y="' + (y + 21) + '" text-anchor="start">' + names[i] + "</text>");
        if (i < v.step) { out.push('<text class="lab" x="198" y="' + (y + 21) + '" text-anchor="end">' + values[i] + "</text>"); }
        if (i < v.step - 1) { out.push('<path class="force" d="M108 ' + (y + 36) + "V" + (y + 50) + 'M104 ' + (y + 46) + "L108 " + (y + 54) + "L112 " + (y + 46) + 'Z"/>'); }
      }
      [1e3, 1e4, 1e5].forEach(function (x, k) {
        out.push('<line class="grid" x1="' + t.f2(px(x)) + '" y1="' + FOOT + '" x2="' + t.f2(px(x)) + '" y2="' + TOP + '"/>');
        out.push('<text class="num" x="' + t.f2(px(x)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + t.num(x, 0) + "</text>");
      });
      [0.01, 0.02, 0.05, 0.1].forEach(function (f) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(f)) + '" x2="' + R + '" y2="' + t.f2(py(f)) + '"/>');
        out.push('<text class="num" x="' + (L - 5) + '" y="' + t.f2(py(f) + 4) + '" text-anchor="end">' + t.num(f, f < 0.1 ? 2 : 1) + "</text>");
      });
      out.push('<path class="axis" d="M' + L + " " + TOP + "V" + FOOT + "H" + R + '"/>');
      out.push('<line class="line" x1="' + t.f2(px(1000)) + '" y1="' + t.f2(py(0.064)) + '" x2="' + t.f2(px(2300)) + '" y2="' + t.f2(py(64 / 2300)) + '"/>');
      for (i = 0; i <= 40; i++) { re = 4000 * Math.pow(25, i / 40); line += (i ? "L" : "M") + t.f2(px(re)) + " " + t.f2(py(factor(re))); }
      out.push('<path class="path" d="' + line + '"/>');
      out.push('<text class="lab" x="' + L + '" y="30" text-anchor="middle">' + (vi ? "hệ số f" : "factor f") + "</text>");
      out.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">Re</text>');
      if (v.step >= 2) { out.push('<circle class="dot" r="4" cx="' + t.f2(px(a.re)) + '" cy="' + FOOT + '"/>'); }
      if (v.step >= 3) {
        out.push('<path class="alt" d="M' + t.f2(px(a.re)) + " " + FOOT + "V" + t.f2(py(a.f)) + "H" + L + '"/>');
        out.push('<circle class="dot" r="5" cx="' + t.f2(px(a.re)) + '" cy="' + t.f2(py(a.f)) + '"/>');
        out.push('<circle class="dot-a" r="4" cx="' + L + '" cy="' + t.f2(py(a.f)) + '"/>');
      }
      return out.join("");
    },
  };
})());

/* O2, chapter 10: from the speed of a ring and three shares to the factor of one place. The still twin is figs/O2/o2-10-factor-slider.py. The bars stand
   on the line of one place of benzene, on a scale in powers of ten. */
chbFigure("factor-slider", (function () {
  var W = 420, H = 230, X0 = 70, X1 = 400, TOP = 20, LOW = 190, MIN = -4, MAX = 6;
  var BARS = [["fo", "ortho", "#1D4ED8"], ["fm", "meta", "#B45309"], ["fp", "para", "#0F6868"]];
  var UP = { "-": "\u207b", 0: "\u2070", 1: "\u00b9", 2: "\u00b2", 3: "\u00b3", 4: "\u2074", 5: "\u2075", 6: "\u2076" };
  function y(power) { return LOW - (LOW - TOP) * (Math.max(MIN, Math.min(MAX, power)) - MIN) / (MAX - MIN); }
  function words(f) { return f === 0 ? "0" : f >= 100 ? String(+f.toPrecision(3)) : f >= 0.0001 ? String(+f.toPrecision(2)) : "< 0.0001"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = Math.pow(10, v.power), o = v.ortho, m = Math.min(v.meta, 100 - o), p = 100 - o - m;
      var f = { fo: 6 * r * o / 200, fm: 6 * r * m / 200, fp: 6 * r * p / 100 }, all = [f.fo, f.fm, f.fp], high = Math.max.apply(null, all), low = Math.min.apply(null, all);
      var say = o + v.meta > 100 ? "full" : high < 1.4 * low ? "even" : (r >= 1 ? "fast-" : "slow-") + (f.fm === high ? "meta" : "near");
      return { speed: r, para: p, fo: f.fo, fm: f.fm, fp: f.fp, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      for (var n = MIN; n <= MAX; n += 2) {
        var up = n === 0 ? "1" : "10" + String(n).split("").map(function (c) { return UP[c]; }).join("");
        out.push('<line class="tick" stroke-opacity="0.4" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(y(n)) + '" y2="' + t.f2(y(n)) + '"/>');
        out.push('<text class="lab" text-anchor="end" x="' + (X0 - 8) + '" y="' + t.f2(y(n) + 5) + '" style="font-size:14px">' + up + "</text>");
      }
      BARS.forEach(function (b, k) {
        var f = m[b[0]], x = X0 + 30 + 104 * k, top = f > 0 ? y(Math.log(f) / Math.LN10) : LOW, one = y(0), high = Math.min(top, one), low = Math.max(top, one);
        out.push('<rect x="' + x + '" y="' + t.f2(high) + '" width="62" height="' + t.f2(low - high) + '" fill="' + b[2] + '" fill-opacity="0.6" stroke="' + b[2] + '" stroke-width="1.2"/>');
        var above = top <= one;
        out.push('<text class="lab" text-anchor="middle" x="' + (x + 31) + '" y="' + t.f2(above ? top - 5 : Math.min(top + 14, LOW - 4)) + '" style="font-size:14px">' + words(f).replace(".", t.lang === "vi" ? "," : ".") + "</text>");
        out.push('<text class="lab" text-anchor="middle" x="' + (x + 31) + '" y="216" style="font-size:14px;font-style:italic">' + b[1] + "</text>");
      });
      out.push('<line stroke="currentColor" stroke-width="2.2" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(y(0)) + '" y2="' + t.f2(y(0)) + '"/>');
      return out.join("");
    },
  };
})());

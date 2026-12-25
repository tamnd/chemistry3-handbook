/* P6, chapter 12: a bell of work, its waste, and the free energy from a limited number of tries; see figure.yaml. */
chbFigure("fast-or-slow-sliders", (function () {
  var W = 440, H = 270, WAY = "#1D4ED8", RED = "#BE123C", FACTOR = "#0F6868", GREY = "#6B7280", LOW = -8, HIGH = 22, X0 = 20, X1 = 420, Y0 = 176, DRAWN = 200;
  // the same numbers as in figs/P6/_p6_12.py: x -> 48271 x mod (2^31 - 1)
  function chances(seed) {
    var s = 7919 * seed, i;
    function next() { s = s * 48271 % 2147483647; return s / 2147483647; }
    for (i = 0; i < 10; i++) next();
    return next;
  }
  var next = chances(14), Z = [], i, r, a;
  for (i = 0; i < 5000; i++) {                                 // ten thousand tries with the mean 0 and the spread 1
    r = Math.sqrt(-2 * Math.log(next()));
    a = 2 * Math.PI * next();
    Z.push(r * Math.cos(a), r * Math.sin(a));
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.pow(10, v.power), waste = v.spread * v.spread / 2, sum = 0, j, found;
      for (j = 0; j < n; j++) sum += Math.exp(-waste - v.spread * Z[j]);
      found = -Math.log(sum / n);
      return { waste: waste, found: found, say: Math.abs(found) < 0.25 ? "near" : found > 0 ? "high" : "low" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], n = Math.pow(10, v.power), s = v.spread, j, w, d = "", under = "", at = [];
      function x(w) { return X0 + (X1 - X0) * (w - LOW) / (HIGH - LOW); }
      function y(w) { return Y0 - 118 * Math.exp(-(w - m.waste) * (w - m.waste) / (2 * s * s)); }
      function line(x1, y1, x2, y2, color, wide, more) {
        out.push('<line x1="' + t.f2(x1) + '" y1="' + t.f2(y1) + '" x2="' + t.f2(x2) + '" y2="' + t.f2(y2) + '" stroke="' + color + '" stroke-width="' + wide + '"' + (more || "") + "/>");
      }
      function text(x, y, s, more) { out.push('<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '"' + (more || "") + ">" + s + "</text>"); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (j = 0; j <= 300; j++) {
        w = LOW + (HIGH - LOW) * j / 300;
        d += (j ? "L" : "M") + t.f2(x(w)) + " " + t.f2(y(w));
        if (w <= 0.001) under += (j ? "L" : "M") + t.f2(x(w)) + " " + t.f2(y(w));
      }
      out.push('<path d="' + under + "L" + t.f2(x(0)) + " " + Y0 + "L" + X0 + " " + Y0 + 'z" fill="' + RED + '" fill-opacity="0.4"/>');
      out.push('<path d="' + d + '" fill="none" stroke="' + WAY + '" stroke-width="2.2"/>');
      line(X0, Y0, X1, Y0, "currentColor", 1.4);
      for (w = -5; w <= 20; w += 5) {
        line(x(w), Y0, x(w), Y0 + 5, "currentColor", 1.2);
        text(x(w), Y0 + 44, w < 0 ? "\u2212" + (-w) : w, ' text-anchor="middle"');
      }
      line(x(0), 40, x(0), Y0, "currentColor", 1.6);
      text(x(0), 32, "ΔA", ' text-anchor="middle"');
      line(x(m.waste), y(m.waste), x(m.waste), Y0, WAY, 1.2, ' stroke-dasharray="4 4"');
      // the tries, each one a short line under the axis
      for (j = 0; j < Math.min(n, DRAWN); j++) {
        w = m.waste + s * Z[j];
        if (w > LOW && w < HIGH) line(x(w), Y0 + 9, x(w), Y0 + 25, w < 0 ? RED : WAY, 1, ' stroke-opacity="0.6"');
      }
      // what the mean of the factors gives
      w = Math.max(LOW, Math.min(HIGH, m.found));
      out.push('<path d="M' + t.f2(x(w)) + " " + (Y0 - 1) + 'l-7 -13h14z" fill="' + FACTOR + '"/>');
      text(420, 22, vi ? "công trung bình" : "mean of the work", ' text-anchor="end" style="fill:' + WAY + '"');
      text(420, 38, "ΔA + " + t.num(m.waste, 2) + " kT", ' text-anchor="end" style="fill:' + WAY + '"');
      text(420, 62, vi ? "từ trung bình các thừa số" : "from the mean of the factors", ' text-anchor="end" style="fill:' + FACTOR + '"');
      text(420, 78, "ΔA " + (m.found < -0.005 ? "\u2212 " : "+ ") + t.num(Math.abs(m.found), 2) + " kT", ' text-anchor="end" style="fill:' + FACTOR + '"');
      text(420, 240, vi ? "công trừ ΔA, tính bằng kT" : "work minus ΔA, in kT", ' text-anchor="end"');
      text(20, 260, (vi ? "số lần thử: " : "tries: ") + (n < 10000 ? n : vi ? "10 000" : "10,000") + (n > DRAWN ? (vi ? ", vẽ " + DRAWN + " lần đầu" : ", the first " + DRAWN + " drawn") : ""));
      return out.join("");
    }
  };
})());

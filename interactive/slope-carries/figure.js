/* F3, chapter 6: a curve hands a small step over with its slope. The curve is 10 (1 - exp(-x/2)).
   The still picture is figs/F3/f3-06-slope-carries.py. */
chbFigure("slope-carries", (function () {
  var W = 400, H = 250, READ = "#4C7391", MEAN = "#B3471B", X0 = 60, Y0 = 212, KX = 38, KY = 18;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function curve(x) { return 10 * (1 - Math.exp(-x / 2)); }
  function px(x) { return (X0 + KX * x).toFixed(1); }
  function py(y) { return (Y0 - KY * y).toFixed(1); }
  function line(x1, y1, x2, y2, style, more) {
    return '<line x1="' + px(x1) + '" y1="' + py(y1) + '" x2="' + px(x2) + '" y2="' + py(y2) + '" style="' + style + '" ' + (more || "") + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var out = (curve(v.place + v.step) - curve(v.place - v.step)) / 2, ratio = out / v.step;
      return { out: out, ratio: ratio, say: ratio > 1.05 ? "grows" : ratio < 0.95 ? "shrinks" : "same" };
    },
    draw: function (v, m, t) {
      var s = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], d = "", i, a = v.place - v.step, b = v.place + v.step;
      [0, 2, 4, 6, 8].forEach(function (k) {
        s.push('<line class="grid" x1="' + px(k) + '" y1="' + py(0) + '" x2="' + px(k) + '" y2="' + py(10.5) + '"/>');
        s.push('<text class="num" x="' + px(k) + '" y="' + (Y0 + 18) + '" text-anchor="middle">' + t.num(k, 0) + "</text>");
      });
      [0, 5, 10].forEach(function (k) {
        s.push('<line class="grid" x1="' + px(0) + '" y1="' + py(k) + '" x2="' + px(8.6) + '" y2="' + py(k) + '"/>');
        s.push('<text class="num" x="' + (X0 - 10) + '" y="' + (Y0 - KY * k + 4) + '" text-anchor="end">' + t.num(k, 0) + "</text>");
      });
      for (i = 0; i <= 86; i += 1) d += (i ? "L" : "M") + px(i / 10) + " " + py(curve(i / 10));
      s.push('<path class="axis" fill="none" stroke-width="2" d="' + d + '"/>');
      [a, b].forEach(function (x) {
        s.push(line(x, 0, x, curve(x), ink("stroke", READ), 'stroke-dasharray="3 3"'));
        s.push(line(x, curve(x), 0, curve(x), ink("stroke", MEAN), 'stroke-dasharray="3 3"'));
      });
      s.push(line(a, 0, b, 0, ink("stroke", READ), 'stroke-width="5"'), line(0, curve(a), 0, curve(b), ink("stroke", MEAN), 'stroke-width="5"'));
      s.push('<circle cx="' + px(v.place) + '" cy="' + py(curve(v.place)) + '" r="4.5" style="' + ink("fill", READ) + '"/>');
      s.push('<text class="lab" x="' + px(b + 0.15) + '" y="' + (Y0 - 8) + '" text-anchor="start" style="' + ink("fill", READ) + '">± ' + t.num(v.step, 2) + "</text>");
      s.push('<text class="lab" x="' + (X0 + 8) + '" y="' + (Y0 - KY * curve(b) - 6).toFixed(1) + '" text-anchor="start" style="' + ink("fill", MEAN) + '">± ' + t.num(m.out, 2) + "</text>");
      return s.join("");
    },
  };
})());

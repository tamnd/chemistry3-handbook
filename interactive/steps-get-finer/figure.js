/* P3, chapter 4: one mole of gas at 25 °C between 2 bar and 1 bar in N equal steps of the pressure. Blue: the work that comes out. Red: what the way back costs more.
   On the right both works on one scale, with the slowest path as a dashed line. See figure.yaml. */
chbFigure("steps-get-finer", (function () {
  var W = 400, H = 225, X0 = 42, X1 = 258, Y0 = 180, Y1 = 34, WORK = "#1D4ED8", HEAT = "#BE123C", INK = "#5A6470", RT = 8.314462618 * 298.15;
  var WORDS = { en: ["volume, L", "pressure, bar", "out", "in", "slowest"], vi: ["thể tích, L", "áp suất, bar", "lượt đi", "lượt về", "chậm nhất"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function vol(p) { return RT / 100 / p; }
  function sums(n) {
    var out = 0, back = 0, k, a, b;
    for (k = 0; k < n; k++) {
      a = 2 - k / n; b = 2 - (k + 1) / n;
      out += 100 * b * (vol(b) - vol(a)); back += 100 * a * (vol(b) - vol(a));
    }
    return [out, back];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = sums(v.n);
      return { out: s[0], back: s[1], gap: s[1] - s[0], say: v.n === 1 ? "one" : v.n < 12 ? "few" : "many" };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, o = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, a, b, d = "";
      function x(l) { return X0 + (X1 - X0) * (l - 10) / 17; }
      function y(p) { return Y0 - (Y0 - Y1) * p / 2.2; }
      function high(j) { return Y0 - (Y0 - Y1) * j / 2600; }
      function box(l, r, p, q, col, part) { o.push('<rect x="' + x(l).toFixed(2) + '" y="' + y(q).toFixed(2) + '" width="' + (x(r) - x(l)).toFixed(2) + '" height="' + (y(p) - y(q)).toFixed(2) + '" stroke-width="0.5" style="' + ink("fill", col, part) + ";" + ink("stroke", col, 60) + '"/>'); }
      function text(px, py, s, how) { o.push('<text class="lab" x="' + px + '" y="' + py + '" text-anchor="' + (how || "middle") + '">' + s + "</text>"); }
      for (k = 0; k < v.n; k++) {
        a = 2 - k / v.n; b = 2 - (k + 1) / v.n;
        box(vol(a), vol(b), 0, b, WORK, 22);
        box(vol(a), vol(b), b, a, HEAT, 45);
      }
      for (k = 0; k <= 60; k++) d += (k ? "L" : "M") + x(11.3 + k * 0.26).toFixed(1) + " " + y(RT / 100 / (11.3 + k * 0.26)).toFixed(1);
      o.push('<path d="' + d + '" fill="none" stroke-width="2.2" style="' + ink("stroke", INK) + '"/>');
      o.push('<path d="M' + X0 + " " + (Y1 - 8) + "V" + Y0 + "H" + (X1 + 6) + '" fill="none" stroke-width="1.4" style="' + ink("stroke", INK) + '"/>');
      [0, 1, 2].forEach(function (p) { text(X0 - 6, y(p) + 4, p, "end"); });
      [12.4, 24.8].forEach(function (l) { text(x(l), Y0 + 16, t.num(l, 1)); });
      text((X0 + X1) / 2, Y0 + 36, w[0]);
      text(X0 - 28, 17, w[1], "start");
      [[m.out, WORK, 304, w[2]], [m.back, HEAT, 354, w[3]]].forEach(function (r) {
        o.push('<rect x="' + (r[2] - 17) + '" y="' + high(r[0]).toFixed(1) + '" width="34" height="' + (Y0 - high(r[0])).toFixed(1) + '" stroke-width="1" style="' + ink("fill", r[1], 45) + ";" + ink("stroke", r[1]) + '"/>');
        text(r[2], Y0 - 8, t.num(r[0], 0));
        text(r[2], Y0 + 16, r[3]);
      });
      k = high(RT * Math.log(2));
      o.push('<line x1="280" x2="380" y1="' + k + '" y2="' + k + '" stroke-width="1.4" stroke-dasharray="5 4" style="' + ink("stroke", INK) + '"/>');
      o.push('<line x1="280" x2="380" y1="' + Y0 + '" y2="' + Y0 + '" stroke-width="1.4" style="' + ink("stroke", INK) + '"/>');
      text(329, Y0 + 36, w[4] + ": " + t.num(1718, 0) + " J");
      return o.join("");
    },
  };
})());

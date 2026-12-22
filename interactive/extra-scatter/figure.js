/* F3, chapter 11: six institutes and one extra scatter that is added to the uncertainty of each. The colours are those of the chapter,
   mixed with the ink of the page. */
chbFigure("extra-scatter", (function () {
  var W = 400, H = 214, IN = "#4C7391", OUT = "#B3471B", X0 = 34, X1 = 392, Y0 = 184, Y1 = 10, LOW = 29, HIGH = 39;
  var SIX = [["IRMM", 34.30, 1.03], ["KRISS", 32.90, 0.69], ["NARL", 34.53, 0.83], ["NIST", 32.42, 0.29], ["NMIJ", 31.90, 0.40], ["NRC", 35.80, 0.38]];

  function Y(v) { return Y0 - (Y0 - Y1) * (v - LOW) / (HIGH - LOW); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function sum(a) { return a.reduce(function (p, q) { return p + q; }, 0); }
  function round(v, k) { return Math.round(v * k) / k; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = SIX.map(function (s) { return 1 / (s[2] * s[2] + v.extra * v.extra); }), all = sum(w);
      var mean = sum(SIX.map(function (s, i) { return w[i] * s[1]; })) / all;
      var chi = sum(SIX.map(function (s, i) { return w[i] * (s[1] - mean) * (s[1] - mean); }));
      return { mean: mean, u: 1 / Math.sqrt(all), value: round(mean, 10), sure: round(1 / Math.sqrt(all), 100), chi: round(chi, 10),
        most: Math.round(100 * w[3] / all), say: chi > 6.5 ? "short" : chi > 3.5 ? "fit" : "long" };
    },
    draw: function (v, m, t) {
      var out = [], k;
      function bar(x, mid, half, width, opacity) {
        [[x, mid - half, x, mid + half], [x - 5, mid - half, x + 5, mid - half], [x - 5, mid + half, x + 5, mid + half]].forEach(function (p) {
          out.push('<line x1="' + p[0] + '" y1="' + t.f2(Y(p[1])) + '" x2="' + p[2] + '" y2="' + t.f2(Y(p[3])) + '" stroke-width="' + width + '" stroke-opacity="' + opacity + '" style="' + ink("stroke", IN) + '"/>');
        });
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + X0 + '" y="' + t.f2(Y(m.mean + m.u)) + '" width="' + (X1 - X0) + '" height="' + t.f2(Y(m.mean - m.u) - Y(m.mean + m.u)) + '" fill-opacity="0.22" style="' + ink("fill", OUT) + '"/>');
      out.push('<line x1="' + X0 + '" y1="' + t.f2(Y(m.mean)) + '" x2="' + X1 + '" y2="' + t.f2(Y(m.mean)) + '" stroke-width="2" style="' + ink("stroke", OUT) + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + Y1 + '"/>');
      for (k = 30; k <= 38; k += 2) {
        out.push('<line class="tick" x1="' + (X0 - 5) + '" y1="' + t.f2(Y(k)) + '" x2="' + X0 + '" y2="' + t.f2(Y(k)) + '"/>');
        out.push(text("num", X0 - 9, Y(k) + 4, t.num(k, 0), "end"));
      }
      SIX.forEach(function (s, i) {
        var x = X0 + 34 + i * 57;
        if (v.extra > 0) bar(x, s[1], Math.sqrt(s[2] * s[2] + v.extra * v.extra), 1.6, 0.5);
        bar(x, s[1], s[2], 2.6, 1);
        out.push('<circle cx="' + x + '" cy="' + t.f2(Y(s[1])) + '" r="4.5" style="' + ink("fill", IN) + '"/>');
        out.push(text("num", x, Y0 + 20, s[0]));
      });
      return out.join("");
    },
  };
})());

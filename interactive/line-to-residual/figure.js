/* F3, chapter 9: the best line through seventeen voltages is laid flat, and what is left is enlarged. Standard potentials of
   the silver/silver chloride electrode in millivolts (Bates and Bower 1954, Table 1); see figure.yaml. The colours are those
   of the chapter (figs/F3/_f3_09.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("line-to-residual", (function () {
  var W = 400, H = 250, READ = "#4C7391", LINE = "#B3471B", REST = "#5B3E8C";
  var T = [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 70, 80, 90, 95];
  var E = [236.55, 234.13, 231.42, 228.57, 225.57, 222.34, 219.04, 215.65, 212.08, 208.35, 204.49, 200.56, 196.49, 187.82, 178.73, 169.52, 165.11];
  var TALL = [90, 90, 90, 90, 90, 60, 40, 27, 18, 12, 10], X0 = 50, X1 = 376, Y0 = 216, Y1 = 16, MID = (Y0 + Y1) / 2;
  var tm = 0, em = 0, sxx = 0, sxy = 0, slope;
  T.forEach(function (q, i) { tm += q / T.length; em += E[i] / T.length; });
  T.forEach(function (q, i) { sxx += (q - tm) * (q - tm); sxy += (q - tm) * E[i]; });
  slope = sxy / sxx;

  function X(q) { return X0 + (X1 - X0) * q / 100; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + anchor + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { tall: TALL[v.step], say: v.step === 0 ? "line" : v.step <= 4 ? "flat" : v.step < 9 ? "zoom" : "bow" };
    },
    draw: function (v, m, t) {
      var out = [], tilt = slope * Math.max(0, 1 - v.step / 4), gap = m.tall > 50 ? 20 : m.tall > 20 ? 5 : 2, k;
      function Y(mv) { return MID - (Y0 - Y1) * mv / m.tall; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = -Math.floor(m.tall / 2 / gap); k <= m.tall / 2 / gap; k++) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(Y(k * gap)) + '" x2="' + X1 + '" y2="' + t.f2(Y(k * gap)) + '"/>');
        out.push(text("num", X0 - 6, Y(k * gap) + 4, v.step === 0 ? t.num((205 + k * gap) / 1000, 3) : t.num(k * gap, 0), "end"));
      }
      out.push(text("lab", X0 + 6, 13, v.step === 0 ? "V" : "mV", "start"));
      for (k = 0; k <= 100; k += 20) {
        out.push('<line class="tick" x1="' + t.f2(X(k)) + '" y1="' + Y0 + '" x2="' + t.f2(X(k)) + '" y2="' + (Y0 + 5) + '"/>');
        out.push(text("num", X(k), Y0 + 18, t.num(k, 0), "middle"));
      }
      out.push(text("lab", X1 + 4, Y0 + 4, "°C", "start"));
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      out.push('<line x1="' + X0 + '" y1="' + t.f2(Y(level(0))) + '" x2="' + X1 + '" y2="' + t.f2(Y(level(100))) + '" stroke-width="1.8" style="' + ink("stroke", LINE) + '"/>');
      T.forEach(function (q, i) {
        var d = E[i] - em - slope * (q - tm), y = Y(level(q) + d);
        if (v.step > 4) out.push('<line x1="' + t.f2(X(q)) + '" y1="' + t.f2(Y(level(q))) + '" x2="' + t.f2(X(q)) + '" y2="' + t.f2(y) + '" stroke-width="1" style="' + ink("stroke", REST) + '"/>');
        out.push('<circle cx="' + t.f2(X(q)) + '" cy="' + t.f2(y) + '" r="3.4" style="' + ink("fill", v.step > 4 ? REST : READ) + '"/>');
      });
      /* The height of the line at q in the picture. At step 0 the middle of the picture is 205 mV; from step 4 on the line lies at 0. */
      function level(q) { return (em - 205) * Math.max(0, 1 - v.step / 4) + tilt * (q - tm); }
      return out.join("");
    },
  };
})());

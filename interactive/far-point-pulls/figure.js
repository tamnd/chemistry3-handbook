/* F3, chapter 9: one of five points moves, and the best line follows. The points are the rounded mean times of the vitamin C
   clock (Kerr and others 2019, Table 1); see figure.yaml. The colours are those of the chapter (figs/F3/_f3_09.py), mixed
   with the ink of the page so that they are light on a dark page. */
chbFigure("far-point-pulls", (function () {
  var W = 400, H = 260, READ = "#4C7391", LINE = "#B3471B";
  var XS = [42, 56, 83, 111, 167], YS = [46, 72, 120, 161, 227], MID = 91.8, MEAN = 125.2, SXX = 9862.8, SXY = 14237.2;
  var X0 = 44, X1 = 380, Y0 = 226, Y1 = 14, XT = [0, 40, 80, 120, 160], YT = [0, 50, 100, 150, 200, 250];

  function X(x) { return X0 + (X1 - X0) * x / 190; }
  function Y(y) { return Y0 - (Y0 - Y1) * y / 280; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function round(v, k) { return Math.round(v * k) / k; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + anchor + '">' + s + "</text>";
  }
  function line(t, a, b, extra) {
    var low = Math.max(0, MID - a / b), high = Math.min(186, MID + (275 - a) / b);
    return '<line x1="' + t.f2(X(low)) + '" y1="' + t.f2(Y(a + b * (low - MID))) + '" x2="' + t.f2(X(high)) + '" y2="' +
      t.f2(Y(a + b * (high - MID))) + '" ' + extra + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var far = XS[v.point - 1] - MID, b = (SXY + far * v.shift) / SXX;
      return { slope: round(b, 10000), height: MEAN + v.shift / 5, far: round(Math.abs(far), 10), change: round(Math.abs(far * v.shift / SXX), 1000),
        say: v.shift === 0 ? "still" : v.point === 3 ? "lift" : "turn" };
    },
    draw: function (v, m, t) {
      var out = [], i, y, k = v.point - 1;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      YT.forEach(function (q) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(Y(q)) + '" x2="' + X1 + '" y2="' + t.f2(Y(q)) + '"/>');
        out.push(text("num", X0 - 6, Y(q) + 4, t.num(q, 0), "end"));
      });
      XT.forEach(function (q) {
        out.push('<line class="tick" x1="' + t.f2(X(q)) + '" y1="' + Y0 + '" x2="' + t.f2(X(q)) + '" y2="' + (Y0 + 5) + '"/>');
        out.push(text("num", X(q), Y0 + 18, t.num(q, 0), "middle"));
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      out.push(line(t, MEAN, SXY / SXX, 'class="ref"'));
      out.push(line(t, m.height, m.slope, 'stroke-width="2" style="' + ink("stroke", LINE) + '"'));
      for (i = 0; i < 5; i++) {
        y = YS[i] + (i === k ? v.shift : 0);
        if (i === k && v.shift !== 0) {
          out.push('<line class="ref" x1="' + t.f2(X(XS[i])) + '" y1="' + t.f2(Y(YS[i])) + '" x2="' + t.f2(X(XS[i])) + '" y2="' + t.f2(Y(y)) + '"/>');
          out.push('<circle cx="' + t.f2(X(XS[i])) + '" cy="' + t.f2(Y(YS[i])) + '" r="3.6" fill="none" stroke-width="1.2" style="' + ink("stroke", READ) + '"/>');
        }
        out.push('<circle cx="' + t.f2(X(XS[i])) + '" cy="' + t.f2(Y(y)) + '" r="' + (i === k ? 5 : 3.6) + '" style="' + ink("fill", READ) + '"/>');
      }
      out.push('<path d="M' + t.f2(X(MID) - 5) + " " + t.f2(Y(m.height) - 5) + "l10 10m0 -10l-10 10" + '" stroke-width="1.8" fill="none" style="' + ink("stroke", LINE) + '"/>');
      return out.join("");
    },
  };
})());

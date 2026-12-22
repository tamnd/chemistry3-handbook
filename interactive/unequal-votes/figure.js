/* F3, chapter 9: the last of five points gets a longer bar, so its square counts less, and the best line follows the others.
   The points are the rounded mean times of the vitamin C clock (Kerr and others 2019, Table 1); see figure.yaml. The colours
   are those of the chapter (figs/F3/_f3_09.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("unequal-votes", (function () {
  var W = 400, H = 270, READ = "#4C7391", LINE = "#B3471B", REST = 10;
  var XS = [42, 56, 83, 111, 167], YS = [46, 72, 120, 161, 227];
  var X0 = 44, X1 = 380, Y0 = 236, Y1 = 14, XT = [0, 40, 80, 120, 160], YT = [0, 50, 100, 150, 200, 250, 300];

  function X(x) { return X0 + (X1 - X0) * x / 190; }
  function Y(y) { return Y0 - (Y0 - Y1) * (y + 20) / 330; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function round(v, k) { return Math.round(v * k) / k; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + anchor + '">' + s + "</text>";
  }
  function best(last) {
    var w = [1, 1, 1, 1, last], n = 0, sx = 0, sy = 0, sxx = 0, sxy = 0, i;
    for (i = 0; i < 5; i++) { n += w[i]; sx += w[i] * XS[i]; sy += w[i] * YS[i]; }
    for (i = 0; i < 5; i++) { sxx += w[i] * Math.pow(XS[i] - sx / n, 2); sxy += w[i] * (XS[i] - sx / n) * YS[i]; }
    return { x: sx / n, y: sy / n, b: sxy / sxx };
  }
  function line(t, f, extra) {
    var low = Math.max(0, f.x - (f.y + 18) / f.b), high = 186;
    return '<line x1="' + t.f2(X(low)) + '" y1="' + t.f2(Y(f.y + f.b * (low - f.x))) + '" x2="' + t.f2(X(high)) + '" y2="' +
      t.f2(Y(f.y + f.b * (high - f.x))) + '" ' + extra + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = Math.pow(REST / v.bar, 2), f = best(w);
      return { slope: round(f.b, 10000), weight: round(w, 1000), mid: round(f.x, 100),
        say: v.bar < REST ? "strong" : v.bar === REST ? "equal" : v.bar < 45 ? "weak" : "gone" };
    },
    draw: function (v, m, t) {
      var out = [], i, u, x, f = best(Math.pow(REST / v.bar, 2));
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
      out.push(line(t, best(1), 'class="ref"'));
      out.push(line(t, f, 'stroke-width="2" style="' + ink("stroke", LINE) + '"'));
      for (i = 0; i < 5; i++) {
        u = i === 4 ? v.bar : REST;
        x = X(XS[i]);
        out.push('<path d="M' + t.f2(x) + " " + t.f2(Y(YS[i] - u)) + "V" + t.f2(Y(YS[i] + u)) + "M" + t.f2(x - 4) + " " + t.f2(Y(YS[i] - u)) + "h8M" +
          t.f2(x - 4) + " " + t.f2(Y(YS[i] + u)) + 'h8" fill="none" stroke-width="1.4" style="' + ink("stroke", READ) + '"/>');
        out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(Y(YS[i])) + '" r="' + (1.8 + 2.6 * Math.min(1.5, REST / u)).toFixed(2) + '" style="' + ink("fill", READ) + '"/>');
      }
      return out.join("");
    },
  };
})());

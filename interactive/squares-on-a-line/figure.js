/* F3, chapter 9: a square on each residual of a line that the reader turns and lifts. The points are the rounded mean times
   of the vitamin C clock (Kerr and others 2019, Table 1); see figure.yaml. The colours are those of the chapter
   (figs/F3/_f3_09.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("squares-on-a-line", (function () {
  var W = 400, H = 300, READ = "#4C7391", LINE = "#B3471B", REST = "#5B3E8C";
  var XS = [42, 56, 83, 111, 167], YS = [46, 72, 120, 161, 227], MID = 91.8, LEAST = 223.657;
  var X0 = 44, Y0 = 264, SCALE = 0.95, XT = [0, 50, 100, 150, 200, 250, 300, 350], YT = [0, 50, 100, 150, 200, 250];

  /* One second and one milligram have the same length, so that a square of seconds is a square on the page. */
  function X(x) { return X0 + SCALE * x; }
  function Y(y) { return Y0 - SCALE * y; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + anchor + '">' + s + "</text>";
  }
  function rest(v, i) { return YS[i] - v.height - v.slope * (XS[i] - MID); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sum = 0, i;
      for (i = 0; i < 5; i++) sum += rest(v, i) * rest(v, i);
      return { sum: sum, times: Math.round(10 * sum / LEAST) / 10, say: sum < LEAST + 0.01 ? "low" : sum < 1.5 * LEAST ? "near" : "far" };
    },
    draw: function (v, m, t) {
      var out = [], i, d, side, low, high;
      function at(x) { return v.height + v.slope * (x - MID); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      YT.forEach(function (y) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(Y(y)) + '" x2="' + t.f2(X(350)) + '" y2="' + t.f2(Y(y)) + '"/>');
        out.push(text("num", X0 - 6, Y(y) + 4, t.num(y, 0), "end"));
      });
      XT.forEach(function (x) {
        if (x > 200) return;
        out.push('<line class="tick" x1="' + t.f2(X(x)) + '" y1="' + Y0 + '" x2="' + t.f2(X(x)) + '" y2="' + (Y0 + 5) + '"/>');
        out.push(text("num", X(x), Y0 + 18, t.num(x, 0), "middle"));
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + t.f2(X(350)) + '" y2="' + Y0 + '"/>');
      for (i = 0; i < 5; i++) {
        d = rest(v, i);
        side = SCALE * Math.abs(d);
        out.push('<rect x="' + t.f2(X(XS[i]) - (d > 0 ? side : 0)) + '" y="' + t.f2(Math.min(Y(YS[i]), Y(at(XS[i])))) + '" width="' + t.f2(side) +
          '" height="' + t.f2(side) + '" stroke-width="1" style="' + ink("stroke", REST) + ";" + ink("fill", REST) + ';fill-opacity:0.3"/>');
      }
      low = Math.max(0, MID - v.height / v.slope);
      high = Math.min(185, MID + (265 - v.height) / v.slope);
      out.push('<line x1="' + t.f2(X(low)) + '" y1="' + t.f2(Y(at(low))) + '" x2="' + t.f2(X(high)) + '" y2="' + t.f2(Y(at(high))) +
        '" stroke-width="2" style="' + ink("stroke", LINE) + '"/>');
      for (i = 0; i < 5; i++) out.push('<circle cx="' + t.f2(X(XS[i])) + '" cy="' + t.f2(Y(YS[i])) + '" r="3.6" style="' + ink("fill", READ) + '"/>');
      /* The five squares once more, as one square of the same area. */
      side = Math.min(120, SCALE * Math.sqrt(m.sum));
      out.push('<rect x="' + t.f2(X(215)) + '" y="' + t.f2(Y0 - side) + '" width="' + t.f2(side) + '" height="' + t.f2(side) +
        '" stroke-width="1" style="' + ink("stroke", REST) + ";" + ink("fill", REST) + ';fill-opacity:0.3"/>');
      out.push(text("lab", X(215), Y0 - side - 8, (t.lang === "vi" ? "gộp lại: " : "all five: ") + t.num(m.sum, 0), "start"));
      return out.join("");
    },
  };
})());

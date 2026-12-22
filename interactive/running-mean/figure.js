/* F3, chapter 3: the mean of the first N results settles. The 100 results of Youden (1984), Table 6, in thousandths of a
   percent of magnesium, spot after spot; see figure.yaml. The colours are those of the chapter (figs/F3/_f3_03.py),
   mixed with the ink of the page so that they are light on a dark page. */
chbFigure("running-mean", (function () {
  var W = 400, H = 226, READ = "#4C7391", MEAN = "#B3471B", SPREAD = "#5B3E8C";
  var DATA = [
    76, 67, 71, 66, 70, 65, 67, 66, 71, 65, 65, 67, 67, 67, 71, 67, 66, 63, 68, 68,
    69, 66, 71, 62, 68, 66, 71, 66, 66, 65, 68, 66, 71, 67, 69, 67, 70, 65, 68, 68,
    73, 70, 69, 68, 68, 66, 69, 67, 70, 68, 70, 65, 65, 68, 67, 69, 67, 73, 64, 68,
    73, 63, 75, 69, 69, 67, 72, 68, 69, 66, 69, 65, 72, 82, 63, 63, 69, 66, 69, 66,
    70, 69, 66, 64, 68, 63, 68, 64, 64, 67, 70, 65, 69, 64, 67, 64, 69, 68, 67, 69];
  var ALL = 67.76, S = 3.0355469778188997;      // the mean and the standard deviation of all 100
  var X0 = 42, X1 = 386, Y0 = 190, Y1 = 16, LOW = 61, HIGH = 83;

  function X(n) { return X0 + (X1 - X0) * n / 101; }
  function Y(v) { return Y0 - (Y0 - Y1) * (v - LOW) / (HIGH - LOW); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function run(n) {
    var sum = 0, i;
    for (i = 0; i < n; i++) sum += DATA[i];
    return sum / n;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var mean = run(v.n), band = S / Math.sqrt(v.n);
      return { mean: mean / 1000, band: band / 1000, say: v.n === 100 ? "end" : Math.abs(mean - ALL) > band ? "out" : "in" };
    },
    draw: function (v, m, t) {
      var out = [], up = [], down = [], line = [], n;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (n = 1; n <= 100; n += 0.5) {
        up.push(t.f2(X(n)) + "," + t.f2(Y(ALL + S / Math.sqrt(n))));
        down.unshift(t.f2(X(n)) + "," + t.f2(Y(ALL - S / Math.sqrt(n))));
      }
      out.push('<polygon fill-opacity="0.22" style="' + ink("fill", SPREAD) + '" points="' + up.concat(down).join(" ") + '"/>');
      for (n = 1; n <= v.n; n++) {
        out.push('<circle r="1.7" fill-opacity="0.7" style="' + ink("fill", READ) + '" cx="' + t.f2(X(n)) + '" cy="' + t.f2(Y(DATA[n - 1])) + '"/>');
        line.push(t.f2(X(n)) + "," + t.f2(Y(run(n))));
      }
      out.push('<polyline fill="none" stroke-width="2" stroke-linejoin="round" style="' + ink("stroke", MEAN) + '" points="' + line.join(" ") + '"/>');
      out.push('<circle r="3.6" style="' + ink("fill", MEAN) + '" cx="' + t.f2(X(v.n)) + '" cy="' + t.f2(Y(run(v.n))) + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/>');
      [62, 66, 70, 74, 78, 82].forEach(function (k) {
        out.push('<line class="tick" x1="' + (X0 - 4) + '" y1="' + t.f2(Y(k)) + '" x2="' + X0 + '" y2="' + t.f2(Y(k)) + '"/>');
        out.push(text("num", X0 - 6, Y(k) + 3.5, t.num(k / 1000, 3), "end"));
      });
      [1, 20, 40, 60, 80, 100].forEach(function (k) {
        out.push('<line class="tick" x1="' + t.f2(X(k)) + '" y1="' + Y0 + '" x2="' + t.f2(X(k)) + '" y2="' + (Y0 + 4) + '"/>');
        out.push(text("num", X(k), Y0 + 15, k));
      });
      out.push(text("lab", X1, Y0 + 31, t.lang === "vi" ? "số kết quả" : "number of results", "end"));
      out.push(text("lab", X0 + 6, Y1, t.lang === "vi" ? "phần trăm magnesium" : "percent of magnesium", "start"));
      return out.join("");
    },
  };
})());

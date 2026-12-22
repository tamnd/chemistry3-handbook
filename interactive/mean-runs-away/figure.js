/* F3, chapter 10: one of five readings moves out; the mean follows and the median stays. The first four readings are those of
   the flour in NIST TN 1900, example E22; see figure.yaml. The colours are those of the chapter (figs/F3/_f3_10.py), mixed
   with the ink of the page so that they are light on a dark page. */
chbFigure("mean-runs-away", (function () {
  var W = 400, H = 150, READ = "#4C7391", FAR = "#B3471B", MID = "#5B3E8C", FOUR = [2.9, 3.1, 3.4, 3.4], X0 = 14, X1 = 386, Y = 96, R = 4.5;

  function X(v) { return X0 + (X1 - X0) * v / 30; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var all = FOUR.concat([v.x]).sort(function (a, b) { return a - b; }), sum = 0;
      all.forEach(function (r) { sum += r; });
      return { mean: Math.round(20 * sum) / 100, median: all[2], say: v.x < 3.4 ? "low" : v.x <= 4 ? "near" : v.x < 14.2 ? "out" : "past" };
    },
    draw: function (v, m, t) {
      var out = [], k, x = X(m.mean), vi = t.lang === "vi", done = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y + '" x2="' + X1 + '" y2="' + Y + '"/>');
      for (k = 0; k <= 30; k += 5) {
        out.push('<line class="tick" x1="' + t.f2(X(k)) + '" y1="' + Y + '" x2="' + t.f2(X(k)) + '" y2="' + (Y + 5) + '"/>');
        out.push(text("num", X(k), Y + 44, t.num(k, 0)));
      }
      out.push('<line x1="' + t.f2(X(m.median)) + '" y1="' + Y + '" x2="' + t.f2(X(m.median)) + '" y2="32" stroke-width="1.8" style="' + ink("stroke", MID) + '"/>');
      out.push(text("lab", X(m.median) - 4, 25, (vi ? "trung vị " : "median ") + t.num(m.median, 1), "start"));
      FOUR.concat([v.x]).forEach(function (r, i) {
        var level = 0;
        while (done.some(function (q) { return q[1] === level && Math.abs(X(q[0]) - X(r)) < 2 * R; })) level++;
        done.push([r, level]);
        out.push('<circle cx="' + t.f2(X(r)) + '" cy="' + t.f2(Y - R - 1 - level * 2 * R) + '" r="' + R + '" style="' + ink("fill", i === 4 ? FAR : READ) + '"/>');
      });
      out.push('<polygon style="' + ink("fill", FAR) + '" points="' + t.f2(x) + "," + Y + " " + t.f2(x - 7) + "," + (Y + 13) + " " + t.f2(x + 7) + "," + (Y + 13) + '"/>');
      out.push(text("lab", x + 11, Y + 20, (vi ? "trung bình " : "mean ") + t.num(m.mean, 2), "start"));
      return out.join("");
    },
  };
})());

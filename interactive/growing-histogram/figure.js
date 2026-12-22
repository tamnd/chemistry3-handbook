/* F3, chapter 3: a histogram that grows with each result. The 100 results of Youden (1984), Table 6, in thousandths of a
   percent of magnesium and in the order of the table; see figure.yaml. The colours are those of the chapter
   (figs/F3/_f3_03.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("growing-histogram", (function () {
  var W = 400, H = 226, READ = "#4C7391", LAST = "#B3471B";
  var DATA = [
    76, 67, 71, 66, 70, 65, 67, 66, 71, 65, 65, 67, 67, 67, 71, 67, 66, 63, 68, 68,
    69, 66, 71, 62, 68, 66, 71, 66, 66, 65, 68, 66, 71, 67, 69, 67, 70, 65, 68, 68,
    73, 70, 69, 68, 68, 66, 69, 67, 70, 68, 70, 65, 65, 68, 67, 69, 67, 73, 64, 68,
    73, 63, 75, 69, 69, 67, 72, 68, 69, 66, 69, 65, 72, 82, 63, 63, 69, 66, 69, 66,
    70, 69, 66, 64, 68, 63, 68, 64, 64, 67, 70, 65, 69, 64, 67, 64, 69, 68, 67, 69];
  var X0 = 36, X1 = 388, Y0 = 188, Y1 = 26, LOW = 61, HIGH = 83, TOP = 16;

  function X(v) { return X0 + (X1 - X0) * (v - LOW) / (HIGH - LOW); }
  function Y(n) { return Y0 - (Y0 - Y1) * n / TOP; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sum = 0, i;
      for (i = 0; i < v.n; i++) sum += DATA[i];
      return { n: v.n, last: DATA[v.n - 1] / 1000, mean: sum / v.n / 1000, say: v.n < 20 ? "few" : v.n < 70 ? "rough" : "hill" };
    },
    draw: function (v, m, t) {
      var out = [], pile = {}, i, k, x, vi = t.lang === "vi";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 5, 10, 15].forEach(function (n) {
        if (n) out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(Y(n)) + '" x2="' + X1 + '" y2="' + t.f2(Y(n)) + '"/>');
        out.push(text("num", X0 - 6, Y(n) + 3.5, n, "end"));
      });
      for (i = 0; i < v.n; i++) {
        k = DATA[i];
        pile[k] = (pile[k] || 0) + 1;
        x = i === v.n - 1;
        out.push('<rect x="' + t.f2(X(k - 0.5)) + '" y="' + t.f2(Y(pile[k])) + '" width="' + t.f2(X(1) - X(0)) + '" height="' + t.f2(Y(0) - Y(1)) +
          '" stroke-width="0.8" style="' + ink("stroke", x ? LAST : READ) + ";" + ink("fill", x ? LAST : READ) + ";fill-opacity:" + (x ? 1 : 0.4) + '"/>');
      }
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      [62, 66, 70, 74, 78, 82].forEach(function (k) {
        out.push('<line class="tick" x1="' + t.f2(X(k)) + '" y1="' + Y0 + '" x2="' + t.f2(X(k)) + '" y2="' + (Y0 + 4) + '"/>');
        out.push(text("num", X(k), Y0 + 15, t.num(k / 1000, 3)));
      });
      out.push(text("lab", X1, Y0 + 31, vi ? "magnesium tìm được (%)" : "magnesium found (%)", "end"));
      out.push(text("lab", X0 + 5, Y1 - 11, vi ? "số kết quả" : "how many results", "start"));
      return out.join("");
    },
  };
})());

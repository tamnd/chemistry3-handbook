/* O2, chapter 14: a hundred chains as dots, and the curve of the good ones against the number of steps. See figure.yaml. */
chbFigure("chain-yield", (function () {

  var W = 460, H = 270, X = 268, Y = 214, WIDE = 170, HIGH = 170, TEAL = "#0F6868", BROWN = "#B45309";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function bar(x1, y1, x2, y2, hex, w, extra) { return line("", x1, y1, x2, y2, ' stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "")); }
  function good(y, n) { return 100 * Math.pow(y / 100, n); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = good(v.y, v.n);
      return { good: s, bad: 100 - s, say: s >= 75 ? "most" : s >= 40 ? "half" : s >= 2 ? "few" : "none" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], path = [], k, n = Math.round(m.good);
      function px(a) { return X + WIDE * a / 100; }
      function py(s) { return Y - HIGH * s / 100; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = 0; k < 100; k++) {
        out.push('<circle r="6.6" cx="' + (28 + 18.5 * (k % 10)) + '" cy="' + (36 + 18.5 * Math.floor(k / 10)) + '" stroke-width="1.3" ' +
          (k < n ? 'fill="' + TEAL + '" fill-opacity="0.75" ' + ink("stroke", TEAL) : 'fill="none" ' + ink("stroke", BROWN)) + "/>");
      }
      out.push(text("lab", 111, 232, vi ? t.num(n, 0) + " trên 100 chuỗi còn tốt" : t.num(n, 0) + " of 100 chains are good"));
      out.push(text("num", 111, 250, vi ? "mỗi chấm là một chuỗi" : "one dot is one chain"));
      [0, 50, 100].forEach(function (s) {
        out.push(line("grid", X, py(s), X + WIDE, py(s)), text("num", X - 6, py(s) + 4, t.num(s, 0), "end"), line("axis", px(s), Y, px(s), Y + 4), text("num", px(s), Y + 17, t.num(s, 0)));
      });
      out.push(line("axis", X, Y, X + WIDE, Y), line("axis", X, Y, X, py(104)));
      out.push(text("lab", X + WIDE / 2, Y + 36, vi ? "số bước" : "number of steps"), text("lab", X - 24, 22, vi ? "% chuỗi tốt" : "% good chains", "start"));
      for (k = 0; k <= 100; k++) path.push(t.f2(px(k)) + "," + t.f2(py(good(v.y, k))));
      out.push('<polyline fill="none" stroke-width="2.4" ' + ink("stroke", TEAL) + ' points="' + path.join(" ") + '"/>');
      out.push(bar(px(v.n), Y, px(v.n), py(m.good), BROWN, 1, ' stroke-dasharray="3 3"'), bar(X, py(m.good), px(v.n), py(m.good), BROWN, 1, ' stroke-dasharray="3 3"'));
      out.push('<circle r="5" cx="' + t.f2(px(v.n)) + '" cy="' + t.f2(py(m.good)) + '" ' + ink("fill", BROWN) + "/>");
      return out.join("");
    },
  };
})());

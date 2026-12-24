/* F5, chapter 10: five cells with thirty copies each. The reader moves the minute, and each copy is whole until its own minute has
   come. The minutes are those of the program of the chapter; see figure.yaml. The still twin is figs/F5/f5-10-thirty-dots.py. */
chbFigure("thirty-dots", (function () {
  var W = 460, H = 208, HERE = "#1D4ED8", GONE = "#B45309";
  var END = [
    [27, 1, 22, 29, 3, 9, 18, 8, 51, 4, 1, 3, 5, 31, 4, 40, 2, 1, 7, 17, 17, 1, 5, 34, 5, 20, 0, 14, 1, 17],
    [4, 54, 1, 5, 2, 5, 5, 18, 6, 32, 14, 5, 39, 17, 19, 14, 29, 6, 17, 8, 16, 2, 14, 5, 6, 9, 28, 2, 1, 20],
    [2, 1, 16, 1, 21, 9, 17, 4, 26, 13, 27, 13, 5, 23, 18, 54, 19, 22, 1, 10, 18, 33, 25, 3, 2, 2, 8, 2, 21, 11],
    [1, 29, 2, 5, 38, 23, 5, 5, 5, 6, 19, 2, 10, 0, 16, 22, 41, 14, 21, 9, 4, 4, 7, 10, 3, 27, 9, 21, 0, 9],
    [11, 1, 3, 4, 16, 10, 2, 27, 14, 1, 1, 14, 4, 4, 11, 8, 3, 6, 3, 4, 4, 19, 18, 4, 11, 18, 17, 1, 7, 5]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }
  function here(end, t) { return end === 0 || end > t; }
  function counts(t) {
    return END.map(function (cell) { return cell.filter(function (e) { return here(e, t); }).length; });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = counts(v.t), all = n.reduce(function (a, b) { return a + b; }, 0), empty = n.filter(function (x) { return x === 0; }).length;
      return { all: all, mean: all / 5, law: 30 * Math.pow(0.5, v.t / 10), most: Math.max.apply(null, n), least: Math.min.apply(null, n), empty: empty,
        say: v.t === 0 ? "start" : v.t === 10 ? "half" : empty ? "late" : "early" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", n = counts(v.t);
      END.forEach(function (cell, i) {
        var x0 = 8 + 90 * i;
        out.push(text("lab", x0 + 42, 22, (vi ? "tế bào " : "cell ") + (i + 1)));
        out.push('<rect class="ref" fill="none" x="' + x0 + '" y="32" width="84" height="112" rx="10"/>');
        cell.forEach(function (e, j) {
          var x = x0 + 9.5 + 13 * (j % 6), y = 48 + 20 * Math.floor(j / 6);
          if (here(e, v.t)) out.push("<circle " + ink("fill", HERE) + ' cx="' + x + '" cy="' + y + '" r="5"/>');
          else out.push('<circle fill="none" stroke-width="1.6" ' + ink("stroke", GONE) + ' cx="' + x + '" cy="' + y + '" r="4.2"/>');
        });
        out.push(text("lab", x0 + 42, 166, n[i] + (vi ? " còn lại" : " left")));
      });
      out.push(text("lab", 230, 196, vi ? "sau " + v.t + " phút" : "after " + v.t + " minutes"));
      return out.join("");
    },
  };
})());

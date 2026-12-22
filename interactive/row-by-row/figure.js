/* F1, chapter 3: the table of the propane flame, step by step, and beside it a column of four numbers that the reader tests in it.
   The six tables are those of figs/F1/f1-03-row-steps.py, made here from the first one by the same moves. */
chbFigure("row-by-row", (function () {
  var W = 420, H = 226, X0 = 44, DX = 47, Y0 = 92, DY = 40, FIT = "#0F6868", LOOK = "#B3471B";
  var MARKS = [[], [0], [1], [1, 2], [1, 2], [0, 1]], T = [[[3, 0, 1, 0], [8, 0, 0, 2], [0, 2, 2, 1]]];
  var EN = ["the start: rows C, H, O", "row 1 divided by 3", "row 2 minus 8 times row 1", "rows 2 and 3 change places",
    "row 2 divided by 2, row 3 by −8/3", "clean the third column with row 3"];
  var VI = ["bắt đầu: các hàng C, H, O", "hàng 1 chia cho 3", "hàng 2 trừ 8 lần hàng 1", "hàng 2 và hàng 3 đổi chỗ",
    "hàng 2 chia cho 2, hàng 3 chia cho −8/3", "dùng hàng 3 để dọn cột thứ ba"];
  function times(m, i, k) { return m.map(function (r, n) { return n === i ? r.map(function (a) { return k * a; }) : r; }); }
  function add(m, i, k, j) { return m.map(function (r, n) { return n === i ? r.map(function (a, q) { return a + k * m[j][q]; }) : r; }); }
  T.push(times(T[0], 0, 1 / 3));
  T.push(add(T[1], 1, -8, 0));
  T.push([T[2][0], T[2][2], T[2][1]]);
  T.push(times(times(T[3], 1, 1 / 2), 2, -3 / 8));
  T.push(add(add(T[4], 0, -1 / 3, 2), 1, -1, 2));

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function big(x, y, s, more) { return '<text x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" font-size="14" text-anchor="middle" ' + (more || 'fill="currentColor"') + ">" + s + "</text>"; }
  function frac(x) {                                    // whole numbers, thirds and quarters
    var d, n;
    for (d = 1; d <= 12; d++) { n = Math.round(x * d); if (Math.abs(n / d - x) < 1e-9) break; }
    return (n < 0 ? "−" : "") + Math.abs(n) + (d > 1 ? "/" + d : "");
  }
  function results(v) {
    var nu = [-1, -v.b, 3, 4];
    return T[v.step - 1].map(function (r) {
      var s = r.reduce(function (a, x, j) { return a + x * nu[j]; }, 0);
      return Math.abs(s) < 1e-9 ? 0 : s;
    });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = results(v), off = r.filter(function (x) { return x !== 0; }).length;
      return { off: off, r1: r[0], r2: r[1], r3: r[2], say: off ? "wrong" : v.step === 6 ? "end" : "right" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], A = T[v.step - 1], vi = t.lang === "vi";
      var nu = [-1, -v.b, 3, 4], i, right = X0 + 3 * DX + 26, xc = right + 44, low = Y0 + 2 * DY + 20, top = Y0 - 24;
      out.push(text("lab", 14, 20, "(" + "abcdef".charAt(v.step - 1) + ") " + (vi ? VI : EN)[v.step - 1], "start"));
      ["C₃H₈", "O₂", "CO₂", "H₂O"].forEach(function (s, j) { out.push(text("lab", X0 + DX * j, 52, s)); });
      function bracket(x, s, a, b) { return '<path class="axis" fill="none" d="M' + (x + 5 * s) + " " + a + "H" + x + "V" + b + "H" + (x + 5 * s) + '"/>'; }
      MARKS[v.step - 1].forEach(function (k) {
        out.push('<rect fill-opacity="0.18" ' + ink("fill", LOOK) + ' x="' + (X0 - 24) + '" y="' + (Y0 + DY * k - 19) + '" width="' + (3 * DX + 48) + '" height="' + (DY - 4) + '"/>');
      });
      for (i = 0; i < 3; i++) A[i].forEach(function (a, j) { out.push(big(X0 + DX * j, Y0 + DY * i + 4, frac(a))); });
      out.push(bracket(X0 - 28, 1, top, low), bracket(right + 2, -1, top, low));
      nu.forEach(function (a, j) { out.push(big(xc, Y0 - 18 + 34 * j, frac(a), j === 1 ? ink("fill", LOOK) : "")); });
      out.push(bracket(xc - 20, 1, top - 16, low + 16), bracket(xc + 20, -1, top - 16, low + 16));
      out.push(big(xc + 44, Y0 + DY + 4, "="));
      results(v).forEach(function (s, k) { out.push(big(xc + 84, Y0 + DY * k + 4, frac(s), ink("fill", s === 0 ? FIT : LOOK) + ' font-weight="600"')); });
      out.push(bracket(xc + 60, 1, top, low), bracket(xc + 108, -1, top, low));
      return out.join("");
    },
  };
})());

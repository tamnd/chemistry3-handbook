/* P6, chapter 13: sixteen squares after each round of the game; see figure.yaml. Bit i of a number is the square i, counted row by row from
   the upper left one; 1 is dark. */
chbFigure("p6-13-play-the-grid", (function () {
  var A = 84, X0 = 52, Y0 = 52, W = 440, H = 440, DARK = "#2B5C9E", RED = "#BE123C", TEMPS = [1.5, 2.232, 3, 5];
  var GRIDS = [
    [50601, 63708, 65519, 65535, 65535, 65535, 65535, 65535, 65535, 65535, 65535, 65535, 65535, 65531, 65535, 65535, 65535, 65535, 65535, 65535, 65535],
    [50601, 60124, 56815, 61149, 32614, 63487, 65535, 65535, 31743, 64927, 65535, 65535, 65023, 65535, 65535, 65527, 65535, 65535, 65535, 32767, 63477],
    [50601, 63574, 65455, 65534, 65535, 65487, 39423, 63419, 31487, 1284, 43746, 65535, 4599, 9, 0, 49664, 3232, 36824, 63991, 40089, 832],
    [50601, 64086, 4011, 49620, 3080, 59110, 7038, 41379, 57048, 29165, 1046, 4225, 53116, 12295, 53136, 13389, 49702, 47513, 18022, 48059, 56473]
  ];
  function dark(v, i) { return (GRIDS[v.cold - 1][v.round] >> i) & 1; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = 0, i;
      for (i = 0; i < 16; i++) n += dark(v, i);
      var mark = Math.abs(n - 8) / 8;
      return { temp: TEMPS[v.cold - 1], dark: n, mark: mark, say: mark === 1 ? "all" : mark >= 0.5 ? "most" : "mixed" };
    },
    draw: function (v) {
      var svg = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', marks = "", i;
      function line(x1, y1, x2, y2) {
        marks += '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" stroke="' + RED + '" stroke-width="7"/>';
      }
      for (i = 0; i < 16; i++) {
        var r = Math.floor(i / 4), k = i % 4, x = X0 + A * k, y = Y0 + A * r, me = dark(v, i);
        svg += '<rect x="' + x + '" y="' + y + '" width="' + A + '" height="' + A + '" fill="' + (me ? DARK : "#FFFFFF") + '" stroke="#6B7280" stroke-width="1.5"/>';
        if (me !== dark(v, 4 * r + (k + 1) % 4)) {              /* the neighbour on the right, over the joined edge too */
          line(x + A, y + 14, x + A, y + A - 14);
          if (k === 3) line(X0, y + 14, X0, y + A - 14);
        }
        if (me !== dark(v, 4 * ((r + 1) % 4) + k)) {
          line(x + 14, y + A, x + A - 14, y + A);
          if (r === 3) line(x + 14, Y0, x + A - 14, Y0);
        }
      }
      return svg + marks;
    }
  };
})());

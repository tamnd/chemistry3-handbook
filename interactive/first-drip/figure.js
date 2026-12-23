/* S1, chapter 4: a sieve on a bowl, five materials, and spoons of water until the first drip. The counts are those of STORY in
   figs/S1/_s1_04.py, and the outlines are those of bowl(), sieve() and flat() in figs/S1/_s1.py, at 70 units for one unit there. */
chbFigure("first-drip", (function () {
  var W = 420, H = 208, X = 150, Y = 184;
  var DRIP = [3, 6, 1, 4, 99];                               // cotton, wool, kitchen paper, writing paper, plastic
  var FILL = ["#A894DC", "#F2A3B7", "#FFFFFF", "#FFFFFF", "#F26B5E"];
  var LINE = ["#4B3A86", "#A33D5C", "#5B6472", "#5B6472", "#8F261D"];
  // the pattern of each material, as in the book: a weave, stitches, a net of dents, ruled lines, dots
  var MARK = ['<path d="M0 0H8M0 0V8" stroke="#D6CBF2" stroke-width="1.6" fill="none"/>', '<path d="M2 4L7 11L12 4" stroke="#CC5F80" stroke-width="2" fill="none"/>',
    '<path d="M0 0L16 16M16 0L0 16" stroke="#B9CFE4" stroke-width="1.8" fill="none"/>', '<path d="M0 5H10" stroke="#A9BBD6" stroke-width="1.6" fill="none"/>',
    '<circle cx="7" cy="6" r="2.8" fill="#FFD0C8"/>'];
  var SIZE = [8, 14, 16, 10, 14];

  function kind(v) { return Math.round(v.cloth) - 1; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = kind(v), n = Math.min(Math.round(v.spoons), DRIP[k]), drips = n === DRIP[k];     // the test stops at the first drip
      return { count: n, say: n === 0 ? "start" : drips ? "drip" : k === 4 ? "on-top" : "not-yet" };
    },
    draw: function (v) {
      var k = kind(v), n = Math.min(Math.round(v.spoons), DRIP[k]), drips = n === DRIP[k], out = [], i, x;
      function path(d, fill, line, width) {
        out.push('<path d="' + d + '" fill="' + fill + '" stroke="' + line + '" stroke-width="' + width + '" stroke-linejoin="round" stroke-linecap="round"/>');
      }
      function oval(x, y, rx, ry, fill, line, width) {
        out.push('<ellipse cx="' + x + '" cy="' + y + '" rx="' + rx + '" ry="' + ry + '" fill="' + fill + '" stroke="' + line + '" stroke-width="' + (width || 1.6) + '"/>');
      }
      function drop(x, y) { path("M" + x + " " + (y - 13) + "q7 11 5 16q-5 7 -10 0q-2 -5 5 -16Z", "#A9DBF2", "#4A9CC7", 1.6); }
      function spoon(x, y, full) {                           // a spoon that stands on its handle, as in the graph
        path("M" + x + " " + y + "V" + (y - 26), "none", full ? "#7A4B22" : "#8C8C94", 6);
        path("M" + x + " " + y + "V" + (y - 26), "none", full ? "#DDAE74" : "#FFFFFF", 3.4);
        oval(x, y - 34, 7.5, 10, full ? "#DDAE74" : "#FFFFFF", full ? "#7A4B22" : "#8C8C94", 1.6);
      }
      out.push('<rect x="1" y="1" width="' + (W - 2) + '" height="' + (H - 2) + '" rx="12" fill="#FFF6E3" stroke="#C9B99C"/>');
      out.push('<defs><pattern id="drip-' + k + '" width="' + SIZE[k] + '" height="' + SIZE[k] + '" patternUnits="userSpaceOnUse">' + MARK[k] + "</pattern></defs>");
      out.push('<rect x="' + (X - 98) + '" y="' + Y + '" width="196" height="11" rx="5" fill="#F4A9A0" stroke="#A5463C" stroke-width="1.4"/>');
      // the bowl, and the water in it
      path("M" + (X - 91) + " " + (Y - 70) + "Q" + (X - 84) + " " + Y + " " + X + " " + Y + "Q" + (X + 84) + " " + Y + " " + (X + 91) + " " + (Y - 70) + "Z", "#FCEBAE", "#8A6A1E", 2.2);
      if (drips) {
        var h = 9, u = Math.sqrt(h / 70), w = 0.93 * u * (91 * u + 168 * (1 - u));
        path("M" + (X - w) + " " + (Y - h) + "Q" + (X - 0.7 * w) + " " + (Y - 2) + " " + X + " " + (Y - 2) + "Q" + (X + 0.7 * w) + " " + (Y - 2) + " " + (X + w) + " " + (Y - h) + "Z", "#A9DBF2", "none", 0);
        oval(X, Y - h, w, 5, "#D3EEFA", "#4A9CC7", 1.4);
      }
      // the sieve
      path("M" + (X + 80) + " " + (Y - 83) + "L" + (X + 150) + " " + (Y - 92), "none", "#3D66A8", 13);
      path("M" + (X + 80) + " " + (Y - 83) + "L" + (X + 150) + " " + (Y - 92), "none", "#CFE0F5", 9.5);
      path("M" + (X - 79) + " " + (Y - 81) + "Q" + (X - 62) + " " + (Y - 36) + " " + X + " " + (Y - 35) + "Q" + (X + 62) + " " + (Y - 36) + " " + (X + 79) + " " + (Y - 81) + "Z", "#CFE0F5", "#3D66A8", 2);
      for (i = -5; i <= 5; i++) path("M" + (X + 11 * i) + " " + (Y - 66) + "V" + (Y - 37 - 0.9 * i * i), "none", "#3D66A8", 0.9);
      oval(X, Y - 83, 84, 19, "#EEF4FC", "#3D66A8", 2.4);
      // the piece of the material, and the water in it or on it
      var piece = "M" + (X - 66) + " " + (Y - 67) + "H" + (X + 66) + "L" + (X + 49) + " " + (Y - 99) + "H" + (X - 49) + "Z";
      path(piece, FILL[k], LINE[k], 2);
      path(piece, "url(#drip-" + k + ")", LINE[k], 2);
      if (n > 0 && k < 4) {
        var s = Math.min(1, 0.35 + 0.65 * n / DRIP[k]);
        out.push('<ellipse cx="' + X + '" cy="' + (Y - 83) + '" rx="' + 50 * s + '" ry="' + 13.5 * s + '" fill="#5B97BE" opacity="0.55"/>');
      } else if (n > 0) {
        oval(X, Y - 84, 12 + 3.8 * n, 4 + 0.95 * n, "#A9DBF2", "#4A9CC7", 1.8);
        path("M" + (X - 6 - 2 * n) + " " + (Y - 86) + "q" + (3 + n) + " -4 " + (6 + 1.6 * n) + " -3", "none", "#FFFFFF", 2.4);
      }
      if (drips) { drop(X - 22, Y - 20); drop(X, Y - 13); drop(X + 24, Y - 22); }
      // the graph: one spoon for each spoon of water, in two rows of five
      for (i = 0; i < 10; i++) {
        x = 322 + 20 * (i % 5);
        spoon(x, i < 5 ? 84 : 158, i < n);
      }
      return out.join("");
    },
  };
})());

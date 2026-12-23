/* A2, chapter 10: the COSY map of linalool with equal steps between the nine signals. Choose a signal, go along its row and find its partners.
   The still twin is figs/A2/a2-10-cosy-linalool.py. */
chbFigure("walk-the-map", (function () {
  var NAMES = "abcdefghi", SHIFT = [5.91, 5.22, 5.12, 5.07, 2.03, 1.69, 1.61, 1.57, 1.28], HOME = [10, 11, 4, 11, 5, 1, 3, 6, 8];
  // the pairs that the chapter uses, the last two of them weak; the measured map has more marks beside the tall signals
  var PAIRS = [[0, 1], [0, 3], [2, 4], [4, 7], [2, 5], [2, 6]], WEAK = 4;
  var X0 = 40, Y1 = 276, STEP = 27, SIDE = 9 * STEP, CX = 424, CY = 128, BOND = 38;
  var COSY = "#1D4ED8", GREY = "#6B7280", INK = "#1a1a1a", WRONG = "#BE123C";
  // linalool: the places of its 11 heavy atoms in units of one bond, and its bonds; atom 9 is the oxygen atom
  var XY = [[-2.91, 0.66], [-2.05, 0.16], [-2.05, -0.84], [-1.18, 0.66], [-0.32, 0.16], [0.55, 0.66], [1.42, 0.16], [2.28, -0.34], [1.92, 1.02], [0.92, -0.71], [1.42, -1.57]];
  var BONDS = [[1, 2], [2, 3], [2, 4], [4, 5], [5, 6], [6, 7], [7, 8], [7, 9], [7, 10], [10, 11]], TWICE = [[2, 4], [10, 11]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function line(x, y, x2, y2, hex, wide, more) {
    return "<line " + (more || "") + ' x1="' + x.toFixed(1) + '" y1="' + y.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + wide + '" ' + ink("stroke", hex) + "/>";
  }
  function text(x, y, words, hex, side, more) {
    return '<text class="lab" font-size="13" ' + (more || "") + ' text-anchor="' + side + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" ' + ink("fill", hex) + ">" + words + "</text>";
  }
  function dot(x, y, r, hex, full, more) {
    return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" stroke-width="1.8" ' + (more || "") + " " + (full ? ink("fill", hex) : 'fill="none" ' + ink("stroke", hex)) + "/>";
  }
  function across(k) { return X0 + (k + 0.5) * STEP; }
  function down(k) { return Y1 - (k + 0.5) * STEP; }
  function atom(n) { return [CX + BOND * XY[n - 1][0], CY - BOND * XY[n - 1][1]]; }
  function partners(k) {
    var out = [];
    PAIRS.forEach(function (p, i) { if (p[0] === k) out.push([p[1], i >= WEAK]); if (p[1] === k) out.push([p[0], i >= WEAK]); });
    return out;
  }

  return {
    view: "0 0 540 300",
    model: function (v) {
      var k = v.signal - 1, p = partners(k);
      return { shift: SHIFT[k], strong: p.filter(function (q) { return !q[1]; }).length, weak: p.filter(function (q) { return q[1]; }).length, say: NAMES[k] };
    },
    draw: function (v) {
      var out = ['<rect class="bg" x="0" y="0" width="540" height="300"/>'], k = v.signal - 1, near = partners(k), i;
      out.push('<rect x="' + X0 + '" y="' + (Y1 - (k + 1) * STEP) + '" width="' + SIDE + '" height="' + STEP + '" fill-opacity="0.12" ' + ink("fill", COSY) + "/>");
      out.push('<rect x="' + X0 + '" y="' + (Y1 - SIDE) + '" width="' + SIDE + '" height="' + SIDE + '" fill="none" stroke-width="1.2" ' + ink("stroke", INK) + "/>");
      out.push(line(X0, Y1, X0 + SIDE, Y1 - SIDE, GREY, 1, 'stroke-dasharray="4 4"'));
      for (i = 0; i < 9; i++) {
        out.push(text(across(i), Y1 - SIDE - 8, NAMES[i], i === k ? WRONG : COSY, "middle", i === k ? 'font-weight="700"' : ""));
        out.push(text(X0 - 12, down(i) + 4, NAMES[i], i === k ? WRONG : COSY, "middle", i === k ? 'font-weight="700"' : ""));
      }
      near.forEach(function (p) {
        out.push(line(across(k), down(k), across(p[0]), down(k), WRONG, 2), line(across(p[0]), down(k), across(p[0]), down(p[0]), WRONG, 2));
      });
      for (i = 0; i < 9; i++) out.push(dot(across(i), down(i), 6, COSY, false));
      PAIRS.forEach(function (p, n) {
        var r = n >= WEAK ? 3 : 6;
        out.push(dot(across(p[0]), down(p[1]), r, COSY, true), dot(across(p[1]), down(p[0]), r, COSY, true));
      });
      // the molecule, with the letters of the protons at their carbon atoms
      BONDS.forEach(function (b) { var p = atom(b[0]), q = atom(b[1]); out.push(line(p[0], p[1], q[0], q[1], INK, 1.6)); });
      TWICE.forEach(function (b) { var p = atom(b[0]), q = atom(b[1]); out.push(line(p[0] + 4, p[1] + 5, q[0] + 4, q[1] + 5, INK, 1.6)); });
      out.push('<rect class="bg" x="' + (atom(9)[0] - 12) + '" y="' + (atom(9)[1] - 11) + '" width="30" height="16"/>', text(atom(9)[0], atom(9)[1] + 2, "OH", INK, "middle"));
      var put = [[-18, 6], [18, 4], [0, -14], [2, 21], [0, 24], [-8, -12], [0, 20], [0, -14], [12, 16]];
      near.concat([[k, false]]).forEach(function (p) { var q = atom(HOME[p[0]]); out.push(dot(q[0], q[1], 7, p[0] === k ? WRONG : COSY, true)); });
      for (i = 0; i < 9; i++) {
        var on = i === k || near.some(function (p) { return p[0] === i; }), a = atom(HOME[i]);
        out.push(text(a[0] + put[i][0], a[1] + put[i][1], NAMES[i], i === k ? WRONG : on ? COSY : GREY, "middle", on ? 'font-weight="700"' : ""));
      }
      return out.join("");
    }
  };
})());

/* A2, chapter 10: the CH3 with the carbon line G in linalool. The carbon atoms at each number of bonds from its hydrogen atoms light up.
   The still twin is figs/A2/a2-10-two-and-three-bonds.py. */
chbFigure("reach-slider", (function () {
  // linalool: the places of its 11 heavy atoms in units of one bond, and its bonds; atom 9 is the oxygen atom
  var XY = [[-2.91, 0.66], [-2.05, 0.16], [-2.05, -0.84], [-1.18, 0.66], [-0.32, 0.16], [0.55, 0.66], [1.42, 0.16], [2.28, -0.34], [1.92, 1.02], [0.92, -0.71], [1.42, -1.57]];
  var BONDS = [[1, 2], [2, 3], [2, 4], [4, 5], [5, 6], [6, 7], [7, 8], [7, 9], [7, 10], [10, 11]], TWICE = [[2, 4], [10, 11]];
  var LINE = ["H", "B", "J", "C", "I", "F", "E", "G", "", "A", "D"], CX = 285, CY = 128, BOND = 78, START = 8;
  var HSQC = "#4D7C0F", HMBC = "#C2410C", GREY = "#6B7280", INK = "#1a1a1a";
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
  function atom(n) { return [CX + BOND * XY[n - 1][0], CY - BOND * XY[n - 1][1]]; }
  // the number of bonds from the hydrogen atoms of G to each atom: one bond to G itself, and then bond by bond
  function far() {
    var d = {}, turn = [START], k, n;
    d[START] = 1;
    for (k = 0; k < turn.length; k++) {
      n = turn[k];
      BONDS.forEach(function (b) {
        var to = b[0] === n ? b[1] : b[1] === n ? b[0] : 0;
        if (to && !d[to]) { d[to] = d[n] + 1; turn.push(to); }
      });
    }
    return d;
  }
  function shift(p, q) {                                 // the second line of a double bond, 7 units beside the first
    var x = q[0] - p[0], y = q[1] - p[1], l = Math.hypot(x, y);
    return [-7 * y / l, 7 * x / l];
  }

  return {
    view: "0 0 540 290",
    model: function (v) {
      var d = far(), here = 0, up = 0, n;
      for (n = 1; n <= 11; n++) if (n !== 9) { if (d[n] === v.bonds) here++; if (d[n] <= v.bonds) up++; }
      return { here: here, up: up, say: v.bonds === 1 ? "own" : v.bonds <= 3 ? "reach" : v.bonds === 4 ? "four" : "far" };
    },
    draw: function (v) {
      var out = ['<rect class="bg" x="0" y="0" width="540" height="290"/>'], d = far(), n;
      BONDS.forEach(function (b) { var p = atom(b[0]), q = atom(b[1]); out.push(line(p[0], p[1], q[0], q[1], INK, 1.8)); });
      TWICE.forEach(function (b) { var p = atom(b[0]), q = atom(b[1]), s = shift(p, q); out.push(line(p[0] + s[0], p[1] + s[1], q[0] + s[0], q[1] + s[1], INK, 1.8)); });
      out.push('<rect class="bg" x="' + (atom(9)[0] - 13) + '" y="' + (atom(9)[1] - 12) + '" width="30" height="20"/>', text(atom(9)[0] + 2, atom(9)[1] + 3, "OH", INK, "middle"));
      for (n = 1; n <= 11; n++) {
        if (n === 9) continue;
        var p = atom(n), on = d[n] <= v.bonds, now = d[n] === v.bonds, hex = !on ? GREY : d[n] === 1 ? HSQC : d[n] <= 3 ? HMBC : GREY;
        out.push('<circle class="bg" cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="14"/>');
        out.push(dot(p[0], p[1], 14, hex, true, 'fill-opacity="' + (now ? 0.3 : on ? 0.12 : 0) + '"'), dot(p[0], p[1], now ? 16 : 14, hex, false));
        out.push(text(p[0], p[1] + 5, LINE[n - 1], on ? hex : GREY, "middle", now ? 'font-weight="700"' : ""));
      }
      return out.join("");
    }
  };
})());

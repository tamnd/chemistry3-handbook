/* O2, chapter 4: one of three partners with C=O and one of three ylides, and the alkene. A table of nine; the still picture is
   figs/O2/o2-04-alkene-in-one-place.py. */
chbFigure("ylide-swap", (function () {
  var W = 470, H = 176, GIVE = "#1D4ED8", TAKE = "#B45309", OXYGEN = "#C30503", L = 24;
  // The end of a double bond: its carbon atoms, and what hangs on it. 0 is CH2, 1 is CHCH3, 2 is C(CH3)2, 3 is a ring of six.
  var CARBONS = [1, 2, 3, 6], PARTNER = [0, 2, 3], YLIDE = [0, 1, 2];
  var NAMES = [["ethene", "propene", "2-methylpropene"], ["2-methylpropene", "2-methylbut-2-ene", "2,3-dimethylbut-2-ene"],
    ["methylidenecyclohexane", "ethylidenecyclohexane", "propan-2-ylidenecyclohexane"]];
  var WHO = ["methanal", "acetone", "cyclohexanone"];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = Math.round(v.partner) - 1, y = Math.round(v.ylide) - 1, name = NAMES[p][y];
      var a = CARBONS[PARTNER[p]], b = CARBONS[YLIDE[y]];
      var ways = NAMES.reduce(function (n, row) { return n + row.filter(function (z) { return z === name; }).length; }, 0);
      return { all: a + b, say: ways > 1 ? "twin" : p === 2 ? "ring" : p === 0 ? "small" : "plain" };
    },
    draw: function (v, m, t) {
      var p = Math.round(v.partner) - 1, y = Math.round(v.ylide) - 1, vi = t.lang === "vi";
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], Y = 70;
      function text(x, h, s, anchor, size, colour) {
        out.push('<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(h) + '" text-anchor="' + anchor + '" style="font-size:' + size + "px" + (colour ? ";fill:" + colour : "") + '">' + s + "</text>");
      }
      function line(points, colour) {
        out.push('<path class="line" fill="none" d="M' + points.map(function (q) { return t.f2(q[0]) + " " + t.f2(q[1]); }).join(" L") + '" style="stroke-width:1.8' + (colour ? ";stroke:" + colour : "") + '"/>');
      }
      // One end of a double bond with its carbon atom at x; side is -1 when its groups are at the left.
      function end(x, kind, side, colour) {
        var c = 0.5 * L, s = 0.866 * L;
        if (kind === 0) text(x + 3 * side * -1, Y + 5, side < 0 ? "H₂C" : "CH₂", side < 0 ? "end" : "start", 14, colour);
        if (kind === 1) line([[x, Y], [x + side * c, Y - s]], colour);
        if (kind === 2) line([[x + side * c, Y - s], [x, Y], [x + side * c, Y + s]], colour);
        if (kind === 3) line([[x, Y], [x + side * c, Y - s], [x + side * (c + L), Y - s], [x + side * 2 * L, Y], [x + side * (c + L), Y + s], [x + side * c, Y + s], [x, Y]], colour);
      }
      function two(a, b, colour) { [-2.2, 2.2].forEach(function (w) { line([[a, Y + w], [b, Y + w]], colour); }); }
      function gap(kind) { return kind === 0 ? 5 : 0; }
      var left = PARTNER[p], right = YLIDE[y], x = 58;
      end(x, left, -1, TAKE);
      two(x + gap(left), x + 22, "");
      text(x + 24, Y + 5, "O", "start", 14, OXYGEN);
      text(x + 57, Y + 5, "+", "middle", 16);
      text(x + 76, Y + 5, "Ph₃P", "start", 14);
      x = 190;
      two(x - 21, x - gap(right), "");
      end(x, right, 1, GIVE);
      out.push('<path class="path" fill="none" d="M222 ' + Y + ' L254 ' + Y + " M247 " + (Y - 4) + " L254 " + Y + " L247 " + (Y + 4) + '"/>');
      x = 320;
      end(x, left, -1, TAKE);
      two(x + gap(left), x + 24 - gap(right), "");
      end(x + 24, right, 1, GIVE);
      text(376, Y + 5, "+", "middle", 16);
      text(392, Y + 5, "O", "start", 14, OXYGEN);
      two(405, 423, "");
      text(426, Y + 5, "PPh₃", "start", 14);
      text(56, 122, WHO[p], "middle", 13);
      text(178, 122, vi ? "ylide" : "the ylide", "middle", 13);
      text(332, 122, NAMES[p][y], "middle", 13);
      text(12, 160, (vi ? "nguyên tử carbon: " : "carbon atoms: ") + CARBONS[left] + " + " + CARBONS[right] + " = " + m.all, "start", 14);
      return out.join("");
    },
  };
})());

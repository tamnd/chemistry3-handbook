/* O1, chapter 13: four alcohols on the ladder of oxidation. The same rungs as in figs/O1/o1-13-oxidation-slider.py: each step takes two electrons, and it needs a
   hydrogen atom on the carbon atom with the oxygen. */
chbFigure("oxidation-slider", (function () {
  var W = 420, H = 236;
  // The rungs from the lowest: name and formula. start is the oxidation number of the carbon atom in the alcohol.
  var LADDERS = [
    { start: -2, rungs: [["methanol", "CH₃−OH"], ["methanal", "H₂C=O"], ["methanoic acid", "H−CO−OH"], ["carbon dioxide", "O=C=O"]] },
    { start: -1, rungs: [["ethanol", "CH₃−CH₂−OH"], ["ethanal", "CH₃−CH=O"], ["ethanoic acid", "CH₃−CO−OH"]] },
    { start: 0, rungs: [["propan-2-ol", "(CH₃)₂CH−OH"], ["propanone", "(CH₃)₂C=O"]] },
    { start: 1, rungs: [["2-methylpropan-2-ol", "(CH₃)₃C−OH"]] }];

  function rung(v) { return Math.min(v.steps, LADDERS[v.alcohol - 1].rungs.length - 1); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = LADDERS[v.alcohol - 1], k = rung(v);
      return { electrons: 2 * k, hydrogens: d.rungs.length - 1 - k, number: d.start + 2 * k, say: "a" + v.alcohol + (v.steps > k ? "end" : "r" + k) };
    },
    draw: function (v, m, t) {
      var d = LADDERS[v.alcohol - 1], k = rung(v), vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(x, y, s, size, anchor) { out.push('<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '" style="font-size:' + size + 'px">' + s + "</text>"); }
      function Y(n) { return 204 - 52 * n; }
      var n = d.rungs.length, top = Y(n - 1) - 28;
      out.push('<path class="glass" d="M20 226V' + (top + 6) + "M250 226V" + (top + 6) + '"/>');
      d.rungs.forEach(function (r, i) {
        out.push('<path class="glass" d="M20 ' + (Y(i) + 20) + 'H250"/>');
        if (i === k) out.push('<rect class="soft" x="27" y="' + (Y(i) - 23) + '" width="216" height="40" rx="5"/>');
        text(135, Y(i) - 6, r[1], 14);
        text(135, Y(i) + 10, r[0], 12);
      });
      if (n < 4) out.push('<path d="M12 ' + (top - 2) + 'H258" fill="none" stroke="#BE123C" stroke-width="4" stroke-linecap="round"/>');
      // the oxidant with the electrons that it has taken
      out.push('<rect class="box" x="300" y="70" width="104" height="104" rx="8"/>');
      text(352, 60, vi ? "chất oxi hoá" : "the oxidant", 13);
      for (var e = 0; e < 2 * k; e++) {
        out.push('<circle class="dot-a" cx="' + (336 + 32 * (e % 2)) + '" cy="' + (92 + 30 * Math.floor(e / 2)) + '" r="7"/>');
        out.push('<path d="M' + (332 + 32 * (e % 2)) + " " + (92 + 30 * Math.floor(e / 2)) + 'h8" fill="none" stroke="#FFFFFF" stroke-width="1.6"/>');
      }
      if (k > 0) {                              // the last pair on its way: from the side of the ladder to its row in the box
        var from = [258, Y(k) + 26], to = [294, 92 + 30 * (k - 1)], n2 = Math.hypot(to[0] - from[0], to[1] - from[1]);
        var ux = (to[0] - from[0]) / n2, uy = (to[1] - from[1]) / n2;
        out.push('<path class="path" d="M' + from[0] + " " + from[1] + "L" + to[0] + " " + to[1] + "M" + t.f2(to[0] - 8 * ux - 4 * uy) + " " + t.f2(to[1] - 8 * uy + 4 * ux) +
          "L" + to[0] + " " + to[1] + "L" + t.f2(to[0] - 8 * ux + 4 * uy) + " " + t.f2(to[1] - 8 * uy - 4 * ux) + '"/>');
      }
      return out.join("");
    },
  };
})());

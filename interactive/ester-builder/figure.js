/* F4, chapter 9: an ester from a chain and an acid, with its two words. The numbers and the words are in figure.yaml. The still twin
   is figs/F4/f4-09-ester-two-names.py. */
chbFigure("ester-builder", (function () {
  var W = 440, H = 200, L = 40, CX = Math.cos(Math.PI / 6), ACID = "#B45309", REST = "#475569";
  var FIRST = [null, "methyl", "ethyl", "propyl", "butyl", "3-methylbutyl"], LAST = [null, "methan", "ethan", "propan", "butan"];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function line(p, q, more) {
    return "<line " + more + ' x1="' + p[0].toFixed(1) + '" y1="' + p[1].toFixed(1) + '" x2="' + q[0].toFixed(1) + '" y2="' + q[1].toFixed(1) + '"/>';
  }
  function text(p, words, hex, side, cls) {
    return '<text class="' + (cls || "lab") + '" text-anchor="' + side + '" ' + ink("fill", hex) + ' x="' + p[0].toFixed(1) + '" y="' + (p[1] + 4.5).toFixed(1) + '">' + words + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.chain + v.acid;
      return { carbons: n, hydrogens: 2 * n, say: v.chain === 2 && v.acid === 4 ? "pineapple" : v.chain === 5 && v.acid === 2 ? "banana" : v.chain === 2 && v.acid === 2 ? "fruity" : "other" };
    },
    draw: function (v, m, t) {
      // the carbon of the C=O stands high at x = 0, the oxygen between is the next point of the zigzag
      var row = v.chain === 5 ? 4 : v.chain, left = v.acid - 1, x0 = W / 2 - (row + 1 - left) * L * CX / 2, y0 = 118;
      function at(k) { return [x0 + k * L * CX, y0 + (k % 2 === 0 ? 0 : L / 2)]; }
      var top = [x0, y0 - L], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, p, q, c = at(0), o = at(1);
      function band(a, b, hex) { out.push(line(a, b, 'stroke-width="21" stroke-linecap="round" stroke-opacity="0.2" ' + ink("stroke", hex))); }
      for (k = -left; k < 1; k++) band(at(k), at(k + 1), ACID);
      band(c, top, ACID);
      for (k = 2; k < row + 1; k++) band(at(k), at(k + 1), REST);
      if (row === 1) out.push("<circle " + ink("fill", REST) + ' fill-opacity="0.2" cx="' + at(2)[0].toFixed(1) + '" cy="' + at(2)[1].toFixed(1) + '" r="10.5"/>');
      if (v.chain === 5) band(at(4), [at(4)[0], at(4)[1] - L], REST);
      for (k = -left; k < row + 1; k++) {
        p = at(k); q = at(k + 1);
        var u = [(q[0] - p[0]) / L, (q[1] - p[1]) / L];
        if (k === 1) p = [p[0] + 9 * u[0], p[1] + 9 * u[1]];
        if (k === 0) q = [q[0] - 9 * u[0], q[1] - 9 * u[1]];
        out.push(line(p, q, 'class="axis" stroke-width="1.6"'));
      }
      if (v.chain === 5) out.push(line(at(4), [at(4)[0], at(4)[1] - L], 'class="axis" stroke-width="1.6"'));
      [-2.4, 2.4].forEach(function (s) { out.push(line([c[0] + s, c[1]], [top[0] + s, top[1] + 9], 'class="axis" stroke-width="1.6"')); });
      out.push(text(top, "O", "#C2261D", "middle"), text(o, "O", "#C2261D", "middle"));
      p = [(o[0] + at(2)[0]) / 2, (o[1] + at(2)[1]) / 2];
      out.push(line([p[0] - 9, p[1] - 15.6], [p[0] + 9, p[1] + 15.6], 'stroke-width="2" stroke-dasharray="4 3" ' + ink("stroke", "#BE123C")));
      out.push(text([W / 2 - 4, 26], FIRST[v.chain], REST, "end"), text([W / 2 + 4, 26], LAST[v.acid] + "oate", ACID, "start"));
      return out.join("");
    },
  };
})());

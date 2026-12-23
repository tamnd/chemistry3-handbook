/* O1, chapter 10: a proton joins one of three alkenes at the end a or at the end b, and a cation is left. The still twin is
   figs/O1/o1-10-cation-chooser.py. */
chbFigure("cation-chooser", (function () {
  var W = 420, H = 190, U = 44, S3 = Math.sin(Math.PI / 3), GOOD = "#1D4ED8", LESS = "#B45309", POOR = "#1D4ED8";
  /* corners (y goes up), the double bond from corner 1 (a) to corner 2 (b), and the other bonds */
  var P = [[0, 0], [S3, 0.5], [2 * S3, 0], [S3, 1.5], [3 * S3, 0.5]];
  var THREE = [{ name: "propene", n: 3, bonds: [[0, 1]] }, { name: "2-methylpropene", n: 4, bonds: [[0, 1], [1, 3]] },
    { name: "2-methylbut-2-ene", n: 5, bonds: [[0, 1], [1, 3], [2, 4]] }];
  var RANK = { en: ["", "primary", "secondary", "tertiary"], vi: ["", "bậc một", "bậc hai", "bậc ba"] };

  /* the alkyl groups at a corner of the double bond when it has the plus sign: its neighbours and the old partner */
  function groups(mol, k) { return 1 + mol.bonds.filter(function (b) { return b[0] === k || b[1] === k; }).length; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var mol = THREE[v.pick - 1], plus = v.to === 1 ? 2 : 1, n = groups(mol, plus), other = groups(mol, 3 - plus);
      return { groups: n, other: other, say: n > other ? "better" : "worse" };
    },
    draw: function (v, m, t) {
      var mol = THREE[v.pick - 1], plus = v.to === 1 ? 2 : 1, vi = t.lang === "vi", base = 118, colour = m.say === "better" ? GOOD : LESS;
      function at(x0, k) { return [x0 + U * P[k][0], base - U * P[k][1]]; }
      function line(p, q) { return '<line stroke="currentColor" stroke-width="1.8" stroke-linecap="round" x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0]) + '" y2="' + t.f2(q[1]) + '"/>'; }
      function text(x, y, s, extra) { return '<text class="lab" text-anchor="middle" x="' + t.f2(x) + '" y="' + t.f2(y) + '" ' + (extra || "") + ">" + s + "</text>"; }
      function bones(x0, two) {
        var out = mol.bonds.concat([[1, 2]]).map(function (b) { return line(at(x0, b[0]), at(x0, b[1])); }).join(""), p = at(x0, 1), q = at(x0, 2);
        if (two) out += line([p[0] + 9, p[1] - 1.5], [q[0] - 1, q[1] - 7.2]);
        return out;
      }
      var left = 34, right = 282, p = at(right, plus), h = at(right, 3 - plus);
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + bones(left, true) + bones(right, false);
      out += text(at(left, 1)[0] - 1, at(left, 1)[1] + 17, "a", 'font-style="italic"') + text(at(left, 2)[0], at(left, 2)[1] + 16, "b", 'font-style="italic"');
      out += '<path class="axis" d="M172 96H246M239 92L246 96L239 100"/>' + text(209, 86, "H\u207a " + (vi ? "vào " : "to ") + '<tspan font-style="italic">' + (v.to === 1 ? "a" : "b") + "</tspan>");
      out += '<circle fill="none" stroke-width="2" ' + ink("stroke", POOR) + ' cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="8"/>';
      out += text(p[0] + (plus === 1 ? 17 : -1), p[1] + (plus === 1 ? -4 : 24), "+", ink("fill", POOR).replace('style="', 'style="font-size:16px;'));
      out += text(h[0] + (plus === 1 ? 2 : 0), h[1] + (plus === 1 ? 17 : 29), vi ? "H mới" : "new H");
      out += text(left + U * S3, 176, mol.name) + text(right + U * S3, 176, RANK[vi ? "vi" : "en"][m.groups], ink("fill", colour));
      return out;
    },
  };
})());

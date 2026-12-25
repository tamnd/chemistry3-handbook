/* O2, chapter 4: an alcohol, a cut beside its OH group, and the two halves. The nine pairs are a fixed table; the still pictures are
   figs/O2/o2-04-cut-beside-the-oh.py and figs/O2/o2-04-halves-of-an-alcohol.py. The places of the atoms are those of the records in structures/. */
chbFigure("halves-of-an-alcohol", (function () {
  var W = 460, H = 214, GIVE = "#1D4ED8", TAKE = "#B45309";
  var M = {
    "pentan-2-ol": { a: [["", -1.732, -0.75], ["", -0.866, -0.25], ["", -0.0, -0.75], ["", 0.866, -0.25], ["", 1.732, -0.75], ["OH", 0.866, 0.75]], b: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [3, 5, 1]] },
    "3-methylhexan-3-ol": { a: [["", 2.049, 0.5], ["", 1.183, -0.0], ["", 0.317, 0.5], ["", -0.549, -0.0], ["", -0.049, -0.866], ["OH", -1.415, -0.5], ["", -1.049, 0.866], ["", -2.049, 0.866]], b: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [3, 5, 1], [3, 6, 1], [6, 7, 1]] },
    "butane-1-3-diol": { a: [["", 1.732, 0.75], ["", 0.866, 0.25], ["OH", 0.866, -0.75], ["", -0.0, 0.75], ["", -0.866, 0.25], ["OH", -1.732, 0.75]], b: [[0, 1, 1], [1, 2, 1], [1, 3, 1], [3, 4, 1], [4, 5, 1]] },
    "butanal": { a: [["", -1.732, -0.25], ["", -0.866, 0.25], ["", 0.0, -0.25], ["", 0.866, 0.25], ["O", 1.732, -0.25]], b: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 2]] },
    "ethanal": { a: [["", -0.866, -0.25], ["", 0.0, 0.25], ["O", 0.866, -0.25]], b: [[0, 1, 1], [1, 2, 2]] },
    "pentan-2-one": { a: [["", -1.732, -0.75], ["", -0.866, -0.25], ["", -0.0, -0.75], ["", 0.866, -0.25], ["", 1.732, -0.75], ["O", 0.866, 0.75]], b: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [3, 5, 2]] },
    "hexan-3-one": { a: [["", -2.165, -0.75], ["", -1.299, -0.25], ["", -0.433, -0.75], ["", 0.433, -0.25], ["O", 0.433, 0.75], ["", 1.299, -0.75], ["", 2.165, -0.25]], b: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 2], [3, 5, 1], [5, 6, 1]] },
    "butan-2-one": { a: [["", -1.299, 0.25], ["", -0.433, 0.75], ["", 0.433, 0.25], ["", 1.299, 0.75], ["O", 0.433, -0.75]], b: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [2, 4, 2]] },
    "3-hydroxypropanal": { a: [["OH", -1.732, -0.25], ["", -0.866, 0.25], ["", 0.0, -0.25], ["", 0.866, 0.25], ["O", 1.732, -0.25]], b: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 2]] },
    "4-hydroxybutan-2-one": { a: [["", 1.732, 0.75], ["", 0.866, 0.25], ["O", 0.866, -0.75], ["", -0.0, 0.75], ["", -0.866, 0.25], ["OH", -1.732, 0.75]], b: [[0, 1, 1], [1, 2, 2], [1, 3, 1], [3, 4, 1], [4, 5, 1]] },
    "ethylmagnesium-bromide": { a: [["", 0.866, 0.25], ["", 0.0, -0.25], ["MgBr", -0.866, 0.25]], b: [[0, 1, 1], [1, 2, 1]] },
    "propylmagnesium-bromide": { a: [["", -1.299, -0.25], ["", -0.433, 0.25], ["", 0.433, -0.25], ["MgBr", 1.299, 0.25]], b: [[0, 1, 1], [1, 2, 1], [2, 3, 1]] },
    "2-hydroxyethylmagnesium-bromide": { a: [["OH", 1.299, -0.25], ["", 0.433, 0.25], ["", -0.433, -0.25], ["MgBr", -1.299, 0.25]], b: [[0, 1, 1], [1, 2, 1], [2, 3, 1]] }
  };
  // The alcohol, the carbon atom with OH, and for each cut: the atom on the other side (-1 is the hydrogen atom), the partner, the giver, and whether the
  // two can live together (1), the partner has a proton for the giver (2) or the giver has one for itself (3).
  var TABLE = [
    { name: "pentan-2-ol", at: 3, cuts: [[4, "butanal", "methyl", 1], [2, "ethanal", "propylmagnesium-bromide", 1], [-1, "pentan-2-one", "hydride", 1]] },
    { name: "3-methylhexan-3-ol", at: 3, cuts: [[4, "hexan-3-one", "methyl", 1], [6, "pentan-2-one", "ethylmagnesium-bromide", 1], [2, "butan-2-one", "propylmagnesium-bromide", 1]] },
    { name: "butane-1-3-diol", at: 1, cuts: [[0, "3-hydroxypropanal", "methyl", 2], [3, "ethanal", "2-hydroxyethylmagnesium-bromide", 3], [-1, "4-hydroxybutan-2-one", "hydride", 1]] }];

  function carbons(name) { return name === "methyl" ? 1 : name === "hydride" ? 0 : M[name].a.filter(function (a) { return a[0] === ""; }).length; }
  // The atoms on the side of n when the bond between n and stop is cut.
  function piece(m, n, stop) {
    var seen = [n], k;
    for (k = 0; k < seen.length; k++) {
      m.b.forEach(function (b) {
        [[b[0], b[1]], [b[1], b[0]]].forEach(function (e) { if (e[0] === seen[k] && e[1] !== stop && seen.indexOf(e[1]) < 0) seen.push(e[1]); });
      });
    }
    return seen;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var line = TABLE[Math.round(v.alcohol) - 1], c = line.cuts[Math.round(v.cut) - 1];
      return { partner: carbons(c[1]), giver: carbons(c[2]), plans: line.cuts.filter(function (x) { return x[3] === 1; }).length,
        say: c[3] === 2 ? "partner" : c[3] === 3 ? "itself" : c[2] !== "hydride" ? "carbon" : line.name === "butane-1-3-diol" ? "mild" : "hydride" };
    },
    draw: function (v, m, t) {
      var line = TABLE[Math.round(v.alcohol) - 1], n = Math.round(v.cut) - 1, c = line.cuts[n], good = c[3] === 1, vi = t.lang === "vi";
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(x, y, s, anchor, size, colour) {
        out.push('<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + anchor + '" style="font-size:' + size + "px" + (colour ? ";fill:" + colour : "") + '">' + s + "</text>");
      }
      function stroke(p, q, w, colour, dash) {
        out.push('<path class="line" fill="none" d="M' + t.f2(p[0]) + " " + t.f2(p[1]) + " L" + t.f2(q[0]) + " " + t.f2(q[1]) + '" style="stroke-width:' + w + (colour ? ";stroke:" + colour : "") +
          (dash ? ";stroke-dasharray:" + dash : "") + '"/>');
      }
      // A skeleton with its middle at (x, y). colour gives the colour of an atom, or nothing. Gives back the places.
      function skeleton(mol, x, y, s, colour) {
        var at = mol.a.map(function (a) { return [x + s * a[1], y - s * a[2]]; });
        mol.b.forEach(function (b) {
          var p = at[b[0]], q = at[b[1]], d = Math.hypot(q[0] - p[0], q[1] - p[1]), u = [(q[0] - p[0]) / d, (q[1] - p[1]) / d];
          var a = mol.a[b[0]][0] ? 9 : 0, e = mol.a[b[1]][0] ? 9 : 0, c1 = colour(b[0]), c2 = colour(b[1]);
          (b[2] === 2 ? [-2, 2] : [0]).forEach(function (w) {
            stroke([p[0] + a * u[0] - w * u[1], p[1] + a * u[1] + w * u[0]], [q[0] - e * u[0] - w * u[1], q[1] - e * u[1] + w * u[0]], 1.8, c1 === c2 ? c1 : "");
          });
        });
        mol.a.forEach(function (a, k) {
          if (!a[0]) return;
          var b = mol.b.filter(function (z) { return z[0] === k || z[1] === k; })[0], o = at[b[0] === k ? b[1] : b[0]], left = o[0] > at[k][0] + 2;
          text(at[k][0] + (left ? 5 : -5), at[k][1] + 5, left && a[0] === "OH" ? "HO" : left && a[0] === "MgBr" ? "BrMg" : a[0], left ? "end" : "start", 14, a[0].charAt(0) === "O" ? "#C30503" : colour(k));
        });
        return at;
      }
      var mol = M[line.name], other = c[0] >= 0 ? piece(mol, c[0], line.at) : [];
      var at = skeleton(mol, 112, 82, 36, function (k) { return other.indexOf(k) >= 0 ? GIVE : TAKE; }), p = at[line.at], ends = line.cuts.map(function (z) { return z[0] >= 0 ? at[z[0]] : null; });
      line.cuts.forEach(function (z, k) {
        if (z[0] >= 0) return;
        // The hydrogen atom stands opposite to the OH group.
        var h = [p[0], p[1] + (line.name === "pentan-2-ol" ? 29 : -29)];
        ends[k] = h;
        stroke(p, [p[0] + 0.62 * (h[0] - p[0]), p[1] + 0.62 * (h[1] - p[1])], 1.8, k === n ? GIVE : TAKE);
        text(h[0], h[1] + 5, "H", "middle", 14, k === n ? GIVE : TAKE);
      });
      ends.forEach(function (q, k) {
        var o = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], d = Math.hypot(q[0] - p[0], q[1] - p[1]), u = [-(q[1] - p[1]) / d, (q[0] - p[0]) / d], long = k === n ? 13 : 8;
        stroke([o[0] - long * u[0], o[1] - long * u[1]], [o[0] + long * u[0], o[1] + long * u[1]], k === n ? 2.6 : 1.4, "", "2 3");
      });
      text(112, 180, line.name.replace("1-3", "1,3"), "middle", 14);
      text(112, 199, vi ? "nhát cắt " + (n + 1) : "cut " + (n + 1), "middle", 13);
      text(232, 88, "⇒", "middle", 24);
      skeleton(M[c[1]], 320, 48, 27, function () { return TAKE; });
      text(320, 92, c[1], "middle", 13);
      text(320, 116, "+", "middle", 17);
      if (c[2] === "methyl") text(320, 152, "CH₃-MgBr", "middle", 15, GIVE);
      else if (c[2] === "hydride") text(320, 152, ":H⁻", "middle", 16, GIVE);
      else skeleton(M[c[2]], 308, 146, 27, function () { return GIVE; });
      text(320, 180, c[2] === "hydride" ? (vi ? "một hydride dịu" : "a mild hydride") : vi ? "tác nhân carbon-kim loại" : "a carbon-metal reagent", "middle", 13);
      out.push(good ? '<path class="path a" fill="none" d="M424 100 L432 109 L447 86"/>' : '<path class="line" fill="none" style="stroke:#BE123C;stroke-width:3" d="M426 88 L444 108 M444 88 L426 108"/>');
      return out.join("");
    },
  };
})());

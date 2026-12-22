/* F4, chapter 8: the numbers of the branches from the left and from the right end of a chain. The numbers are in figure.yaml. The
   still twin is figs/F4/f4-08-number-both-ways.py. */
chbFigure("locant-chooser", (function () {
  var W = 400, H = 190, L = 40, MARK = "#0F6868", COUNT = "#B45309", SIDE = "#1D4ED8";
  // the length of the chain, and the places of the methyl groups from the left
  var MOLS = [{ n: 5, at: [2, 2, 4] }, { n: 7, at: [3, 5, 5] }, { n: 10, at: [2, 7, 8] }];

  function up(a, b) { return a - b; }
  function set(m, end) { return m.at.map(function (k) { return end === 1 ? k : m.n + 1 - k; }).sort(up); }
  function less(a, b) {
    for (var i = 0; i < a.length; i++) if (a[i] !== b[i]) return a[i] < b[i];
    return true;
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = set(MOLS[v.mol - 1], v.end), b = set(MOLS[v.mol - 1], 3 - v.end);
      return { first: a[0], second: a[1], third: a[2], of: b[0], os: b[1], ot: b[2], say: less(a, b) ? "lower" : "higher" };
    },
    draw: function (v, m) {
      var mol = MOLS[v.mol - 1], dx = L * Math.cos(Math.PI / 6), x0 = (W - dx * (mol.n - 1)) / 2, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function at(k) { return [x0 + dx * (k - 1), k % 2 ? 84 : 104]; }
      function line(p, q, more) {
        return "<line " + more + ' x1="' + p[0].toFixed(1) + '" y1="' + p[1].toFixed(1) + '" x2="' + q[0].toFixed(1) + '" y2="' + q[1].toFixed(1) + '"/>';
      }
      var k, p, s, leans, here;
      for (k = 1; k <= mol.n; k++) {
        p = at(k); s = k % 2 ? -1 : 1;
        here = mol.at.filter(function (j) { return j === k; }).length;
        leans = here === 1 ? [0] : here === 2 ? [-1, 1] : [];
        leans.forEach(function (e) {
          out.push(line(p, [p[0] + e * L / 2, p[1] + s * L * (e ? 0.866 : 1)], 'stroke-width="2.6" ' + ink("stroke", SIDE)));
        });
        if (k > 1) out.push(line(at(k - 1), p, 'class="axis" stroke-width="1.6"'));
        out.push('<text class="num" text-anchor="middle" ' + ink("fill", COUNT) + ' x="' + p[0].toFixed(1) + '" y="' + (p[1] + -s * 13 + 4).toFixed(1) + '">' + (v.end === 1 ? k : mol.n + 1 - k) + "</text>");
      }
      var colour = m.say === "lower" ? MARK : "#BE123C";
      out.push('<text class="lab" text-anchor="middle" ' + ink("fill", colour) + ' x="' + W / 2 + '" y="176">' + [m.first, m.second, m.third].join(", ") + (m.say === "lower" ? "  ✓" : "  ✗") + "</text>");
      return out.join("");
    },
  };
})());

/* F4, chapter 11: the tournament of four groups on one centre, that is, the first rule of Cahn, Ingold and Prelog. Each group is
   a tree of atoms with the copies of its multiple bonds (*). The trees and the comparison are those of figs/F4/_f4_11.py. */
chbFigure("rank-any-four", (function () {
  var W = 470, H = 330, DEEP = 4, Z = { H: 1, C: 6, N: 7, O: 8, S: 16, Cl: 17 }, RANK = ["#B45309", "#0F6868", "#1D4ED8", "#475569"];
  var COLOURS = chbSpace.COLOURS, h = ["H"], M = ["C", h, h, h], CO = [["O*"], ["O", ["C*"]]];
  var GROUPS = [["CH3", M], ["OH", ["O", h]], ["CH2SH", ["C", ["S", h], h, h]], ["CHO", ["C", CO[0], CO[1], h]], ["H", h],
    ["CH(CH3)2", ["C", M, M, h]], ["CN", ["C", ["N*"], ["N*"], ["N", ["C*"], ["C*"]]]], ["NH2", ["N", h, h]], ["Cl", ["Cl"]],
    ["CH2CH3", ["C", M, h, h]], ["COOH", ["C", CO[0], CO[1], ["O", h]]], ["CH2NH2", ["C", ["N", h, h], h, h]], ["SH", ["S", h]],
    ["CH=CH2", ["C", ["C*"], ["C", ["C*"], h, h], h]], ["CH2OH", ["C", ["O", h], h, h]], ["CONH2", ["C", CO[0], CO[1], ["N", h, h]]],
    ["OCH3", ["O", M]], ["CH2Cl", ["C", ["Cl"], h, h]]];

  function bare(s) { return s.replace("*", ""); }
  function number(node) { return Z[bare(node[0])]; }
  function below(node) { return node.slice(1); }
  /* two lists of numbers, or lists of such lists: the first difference decides, and an empty place loses */
  function against(a, b) {
    if (typeof a === "number") return a - b;
    for (var i = 0; i < Math.min(a.length, b.length); i++) { var d = against(a[i], b[i]); if (d) return d; }
    return a.length - b.length;
  }
  /* the sets of atoms in sphere d behind the node, those of the higher branches first, as nodes */
  function sphere(node, d) {
    if (d === 1) return [below(node).sort(function (a, b) { return number(b) - number(a) || a[0].length - b[0].length; })];
    return below(node).sort(function (a, b) { return -compare(a, b, d - 1).sign; }).reduce(function (s, x) { return s.concat(sphere(x, d - 1)); }, []);
  }
  function numbers(node, d) { return d === 0 ? [[number(node)]] : sphere(node, d).map(function (s) { return s.map(number); }); }
  /* which of two branches is higher, and the sphere that tells it: 1 for the atoms on the centre, 0 for a tie */
  function compare(a, b, depth) {
    for (var d = 0; d <= depth; d++) { var x = against(numbers(a, d), numbers(b, d)); if (x) return { sign: x > 0 ? 1 : -1, at: d + 1 }; }
    return { sign: 0, at: 0 };
  }

  function run(v) {
    var four = [v.a, v.b, v.c, v.d].map(function (n, i) { return { slot: i, n: n, name: GROUPS[n - 1][0], tree: GROUPS[n - 1][1] }; });
    four.sort(function (x, y) { return -compare(x.tree, y.tree, DEEP).sign || x.slot - y.slot; });
    four.forEach(function (g, i) {
      g.tie = false;
      g.rounds = 1;
      four.forEach(function (o, j) {
        if (i === j) return;
        var at = compare(g.tree, o.tree, DEEP).at;
        if (at) g.rounds = Math.max(g.rounds, at);
        else g.tie = true;
      });
    });
    return four;
  }

  function small(s) { return s.replace(/(\d)/g, '<tspan dy="2.5" font-size="8">$1</tspan><tspan dy="-2.5">\u200b</tspan>'); }
  function disc(x, y, s, t) {
    var c = COLOURS[bare(s)], copy = s !== bare(s);
    return '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="8.5" ' + (copy ? 'fill="none" stroke="currentColor" stroke-dasharray="2.5 2"' : 'class="atom" fill="' + c[0] + '"') +
      '/><text x="' + t.f2(x) + '" y="' + t.f2(y + 3.6) + '" text-anchor="middle" font-size="10" fill="' + (copy ? "currentColor" : c[1]) + '">' + bare(s) + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var four = run(v), out = { rounds: Math.max.apply(null, four.map(function (g) { return g.rounds; })) };
      var tie = four.some(function (g) { return g.tie; });
      four.forEach(function (g, i) { out["r" + (g.slot + 1)] = tie ? 0 : i + 1; });
      out.say = tie ? "tie" : out.rounds === 1 ? "one" : out.rounds === 2 ? "two" : "three";
      return out;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", four = run(v), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      var X = [98, 142, 222], word = vi ? "vòng " : "sphere ";
      X.slice(0, m.rounds).forEach(function (x, i) { out += '<text class="num" x="' + (i ? x - 8 : x) + '" y="16"' + (i ? "" : ' text-anchor="middle"') + ">" + word + (i + 1) + "</text>"; });
      out += '<text class="num" x="440" y="16" text-anchor="middle">' + (vi ? "hạng" : "rank") + "</text>";
      four.forEach(function (g, i) {
        var y = 42 + 36 * i, d;
        out += '<line class="grid" x1="12" y1="' + (y + 18) + '" x2="458" y2="' + (y + 18) + '"/><text class="lab" style="font-size:13px" x="14" y="' + (y + 4) + '">' + small(g.name) + "</text>" + disc(X[0], y, g.tree[0], t);
        for (d = 1; d < Math.min(g.rounds, 3); d++) {
          var x = X[d];
          sphere(g.tree, d).forEach(function (s) {
            s.forEach(function (a) { out += disc(x, y, a[0], t); x += 19; });
            if (s.length) x += 10;
          });
        }
        out += g.tie ? '<text class="lab" style="font-size:14px" x="440" y="' + (y + 5) + '" text-anchor="middle">=</text>' : m.say === "tie" ? "" :
          '<circle cx="440" cy="' + y + '" r="10" fill="' + RANK[i] + '"/><text x="440" y="' + (y + 4) + '" text-anchor="middle" font-size="12" font-weight="bold" fill="#FFFFFF">' + (i + 1) + "</text>";
      });
      var on = [v.a, v.b, v.c, v.d];
      GROUPS.forEach(function (g, i) {
        out += '<text class="num" style="font-size:11px" x="' + (14 + 115 * (i % 4)) + '" y="' + (218 + 24 * Math.floor(i / 4)) + '"' + (on.indexOf(i + 1) >= 0 ? ' font-weight="bold"' : "") + ">" + (i + 1) + ": " + small(g[0]) + "</text>";
      });
      return out + '<line class="line" x1="12" y1="194" x2="458" y2="194" stroke-width="0.8"/>';
    },
  };
})());

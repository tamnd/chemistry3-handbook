/* O1, chapter 10: two pieces with C=O make an alkene. The still twin is figs/O1/o1-10-puzzle-of-the-pieces.py. */
chbFigure("puzzle-of-the-pieces", (function () {
  var W = 420, H = 240, U = 34, RED = "#C30503";
  /* the groups on the carbon atom of C=O, as numbers of carbon atoms: 0 is H, 1 is CH3, 2 is CH2CH3 */
  var PIECES = [{ en: "methanal", g: [0, 0] }, { en: "ethanal", g: [0, 1] }, { en: "propanal", g: [0, 2] }, { en: "propan-2-one", g: [1, 1] }];
  var NAMES = { 11: "ethene", 12: "propene", 13: "but-1-ene", 14: "2-methylpropene", 22: "but-2-ene", 23: "pent-2-ene", 24: "2-methylbut-2-ene",
    33: "hex-3-ene", 34: "2-methylpent-2-ene", 44: "2,3-dimethylbut-2-ene" };
  function carbons(p) { return 1 + p.g[0] + p.g[1]; }
  function hand(p) { return p.g[0] !== p.g[1]; }                    // two different groups on this end
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = PIECES[v.left - 1], b = PIECES[v.right - 1], n = carbons(a) + carbons(b), two = hand(a) && hand(b);
      return { carbon: n, hydrogen: 2 * n, forms: two ? 2 : 1, say: two ? "two" : v.left === v.right ? "equal" : "one" };
    },
    draw: function (v, m, t) {
      var a = PIECES[v.left - 1], b = PIECES[v.right - 1], vi = t.lang === "vi";
      function line(p, q, extra) { return '<line ' + (extra || 'stroke="currentColor"') + ' stroke-width="1.8" stroke-linecap="round" x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0]) + '" y2="' + t.f2(q[1]) + '"/>'; }
      function text(x, y, s, extra) { return '<text class="lab" text-anchor="middle" x="' + t.f2(x) + '" y="' + t.f2(y) + '" ' + (extra || "") + ">" + s + "</text>"; }
      function go(p, deg, r) { return [p[0] + r * Math.cos(deg * Math.PI / 180), p[1] - r * Math.sin(deg * Math.PI / 180)]; }
      function twin(p, q) {                                           // two lines side by side
        var d = Math.hypot(q[0] - p[0], q[1] - p[1]), nx = -(q[1] - p[1]) / d * 2.6, ny = (q[0] - p[0]) / d * 2.6;
        return line([p[0] + nx, p[1] + ny], [q[0] + nx, q[1] + ny]) + line([p[0] - nx, p[1] - ny], [q[0] - nx, q[1] - ny]);
      }
      /* the groups of a piece: the double bond leaves at the angle `out`, the two groups at 120 degrees from it */
      function side(p, piece, out, flip, next) {
        return piece.g.map(function (n, i) {
          var s = (i === 0 ? 1 : -1) * flip, q, s1;
          if (n === 0) return "";
          q = go(p, out + 120 * s, U); s1 = line(p, q);
          return n === 2 ? s1 + line(q, go(q, out + next * s, U)) : s1;
        }).join("");
      }
      function piece(x, y, k) {
        var o, mid = x;
        if (PIECES[k - 1].g[1] === 2) x -= 20;
        o = go([x, y], 90, U);
        return twin([x, y], go([x, y], 90, U - 9)) + side([x, y], PIECES[k - 1], 90, 1, 60) + text(o[0], o[1] + 3, "O", ink("fill", RED).replace('style="', 'style="font-size:14px;')) +
          text(mid, 118, PIECES[k - 1].en);
      }
      var p = [W / 2 - U / 2, 178], q = [W / 2 + U / 2, 178];
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += '<rect class="axis" x="40" y="8" width="150" height="120" rx="6"/><rect class="axis" x="230" y="8" width="150" height="120" rx="6"/>' + text(210, 72, "+");
      out += piece(115, 72, v.left) + piece(305, 72, v.right);
      out += twin(p, q) + side(p, a, 0, 1, 180) + side(q, b, 180, 1, 180);
      out += text(W / 2, 233, NAMES[Math.min(v.left, v.right) * 10 + Math.max(v.left, v.right)] + (m.forms === 2 ? (vi ? ", dạng E" : ", the E form") : ""));
      return out;
    },
  };
})());

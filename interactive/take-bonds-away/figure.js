/* F5, chapter 11: naphthalene as ten atoms and eleven bonds, without the bonds that the reader takes away. The pieces are found
   by a walk with marks. The places are those of structures/naphthalene.yaml. The still twin is figs/F5/f5-11-rings.py. */
chbFigure("take-bonds-away", (function () {
  var W = 440, H = 270, S = 88, BLUE = "#1D4ED8", LOST = "#B45309";
  var AT = [[1.73, -0.5], [1.73, 0.5], [0.87, 1], [0, 0.5], [-0.87, 1], [-1.73, 0.5], [-1.73, -0.5], [-0.87, -1], [0, -0.5], [0.87, -1]]
    .map(function (p) { return [W / 2 + S * p[0], H / 2 - S * p[1]]; });
  var BONDS = [[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 8], [8, 9], [4, 9], [9, 10], [1, 10]];
  var HUES = ["none", "#6D28D9", "#15803D", "#B45309"];         // a ground for each piece when there are more than one

  function gone(v) { return [v.one, v.two, v.three]; }
  function left(v) { return BONDS.map(function (_, i) { return i; }).filter(function (i) { return gone(v).indexOf(i + 1) < 0; }); }
  function pieces(kept) {
    var home = {}, count = 0;
    AT.forEach(function (_, i) {
      if (home[i + 1]) return;
      count += 1;
      var todo = [i + 1];
      home[i + 1] = count;
      while (todo.length) {
        var k = todo.pop();
        kept.forEach(function (b) {
          var a = BONDS[b], j = a[0] === k ? a[1] : a[1] === k ? a[0] : 0;
          if (j && !home[j]) { home[j] = count; todo.push(j); }
        });
      }
    });
    return { home: home, count: count };
  }
  function inRing(kept, b) { return pieces(kept.filter(function (x) { return x !== b; })).count === pieces(kept).count; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var kept = left(v), n = pieces(kept).count, rings = kept.length - AT.length + n;
      return { bonds: kept.length, pieces: n, rings: rings, say: n > 1 ? "broken" : rings ? "ring" : "tree" };
    },
    draw: function (v, m, t) {
      var kept = left(v), home = pieces(kept).home, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function hue(what, colour) { return what + ":color-mix(in srgb, " + colour + " 76%, var(--ink, #1a1a1a))"; }
      BONDS.forEach(function (b, i) {
        var p = AT[b[0] - 1], q = AT[b[1] - 1], here = kept.indexOf(i) >= 0, ring = here && inRing(kept, i), mid = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2];
        out.push('<path d="M' + t.f2(p[0]) + " " + t.f2(p[1]) + "L" + t.f2(q[0]) + " " + t.f2(q[1]) + '" stroke-width="' + (here ? (ring ? 5 : 3) : 1.6) + '"' + (here ? "" : ' stroke-dasharray="3 5"') +
          ' style="' + (here && !ring ? "stroke:currentColor" : hue("stroke", ring ? BLUE : LOST)) + '"/>');
        out.push('<circle cx="' + t.f2(mid[0]) + '" cy="' + t.f2(mid[1]) + '" r="10" class="bg"/><text x="' + t.f2(mid[0]) + '" y="' + t.f2(mid[1] + 4.5) + '" font-size="13" text-anchor="middle" style="' +
          (here ? (ring ? hue("fill", BLUE) : "fill:currentColor") : hue("fill", LOST)) + '"' + (here ? "" : ' text-decoration="line-through"') + ">" + (i + 1) + "</text>");
      });
      AT.forEach(function (p, i) {
        var c = 'cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="16"', h = home[i + 1] - 1;
        out.push("<circle " + c + ' class="bg"/><circle ' + c + ' fill="' + HUES[h] + '" fill-opacity="0.25" stroke="currentColor" stroke-width="1.2"/><text x="' + t.f2(p[0]) + '" y="' + t.f2(p[1] + 5) +
          '" font-size="14" text-anchor="middle" fill="currentColor">' + (i + 1) + "&#160;C</text>");
      });
      return out.join("");
    },
  };
})());

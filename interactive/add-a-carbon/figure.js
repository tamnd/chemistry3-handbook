/* O1, chapter 1: a seventh carbon on each place of the five hexanes. at has the places of the drawing with one bond as the unit, and
   way has the direction of the new bond in degrees, -1 where a carbon is full. Two skeletons are the same if they have the same word:
   a word is read from one carbon outward, with the branches in the order of the alphabet, and the smallest word of all carbons counts. */
chbFigure("add-a-carbon", (function () {
  var W = 440, H = 250, L = 46, MARK = "#0F6868", NEW = "#B45309";
  var HEXANES = [
    { name: "hexane", at: [[-2.165, 0.25], [-1.299, -0.25], [-0.433, 0.25], [0.433, -0.25], [1.299, 0.25], [2.165, -0.25]],
      bonds: [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], way: [150, 270, 90, 270, 90, 330] },
    { name: "2-methylpentane", at: [[-1.732, 0.75], [-0.866, 0.25], [-0.866, -0.75], [0, 0.75], [0.866, 0.25], [1.732, 0.75]],
      bonds: [[0, 1], [1, 2], [1, 3], [3, 4], [4, 5]], way: [150, 210, 270, 90, 270, 30] },
    { name: "3-methylpentane", at: [[-1.732, -0.25], [-0.866, -0.75], [0, -0.25], [0, 0.75], [0.866, -0.75], [1.732, -0.25]],
      bonds: [[0, 1], [1, 2], [2, 3], [2, 4], [4, 5]], way: [150, 270, 30, 90, 270, 30] },
    { name: "2-3-dimethylbutane", at: [[-1.299, 0.25], [-0.433, -0.25], [-0.433, -1.25], [0.433, 0.25], [1.299, -0.25], [0.433, 1.25]],
      bonds: [[0, 1], [1, 2], [1, 3], [3, 4], [3, 5]], way: [150, 210, 270, 30, 330, 90] },
    { name: "2-2-dimethylbutane", at: [[-1.299, 0.683], [-0.433, 0.183], [0.067, -0.683], [-0.933, -0.683], [0.433, 0.683], [1.299, 0.183]],
      bonds: [[0, 1], [1, 2], [1, 3], [1, 4], [4, 5]], way: [150, -1, 300, 210, 90, 330] }
  ];
  var HEPTANES = [
    ["heptane", [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6]]],
    ["2-methylhexane", [[0, 1], [1, 2], [1, 3], [3, 4], [4, 5], [5, 6]]],
    ["3-methylhexane", [[0, 1], [1, 2], [2, 3], [2, 4], [4, 5], [5, 6]]],
    ["3-ethylpentane", [[0, 1], [1, 2], [2, 3], [3, 4], [2, 5], [5, 6]]],
    ["2-4-dimethylpentane", [[0, 1], [1, 2], [1, 3], [3, 4], [4, 5], [4, 6]]],
    ["2-3-dimethylpentane", [[0, 1], [1, 2], [1, 3], [3, 4], [3, 5], [5, 6]]],
    ["2-2-dimethylpentane", [[0, 1], [1, 2], [1, 3], [1, 4], [4, 5], [5, 6]]],
    ["3-3-dimethylpentane", [[0, 1], [1, 2], [2, 3], [2, 4], [2, 5], [5, 6]]],
    ["2-2-3-trimethylbutane", [[0, 1], [1, 2], [1, 3], [1, 4], [4, 5], [4, 6]]]
  ];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function word(n, bonds) {
    function from(i, before) {
      var out = [];
      bonds.forEach(function (b) {
        if (b[0] === i && b[1] !== before) out.push(from(b[1], i));
        if (b[1] === i && b[0] !== before) out.push(from(b[0], i));
      });
      return "(" + out.sort().join("") + ")";
    }
    var all = [], i;
    for (i = 0; i < n; i++) all.push(from(i, -1));
    return all.sort()[0];
  }
  var WORDS = HEPTANES.map(function (h) { return word(7, h[1]); });
  /* the number of the heptane that comes out, or 0 if the carbon is full */
  function made(start, place) {
    var h = HEXANES[start - 1];
    return h.way[place - 1] < 0 ? 0 : WORDS.indexOf(word(7, h.bonds.concat([[place - 1, 6]]))) + 1;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = made(v.start, v.place), list = [], s, p;
      for (s = 1; s <= v.start; s++) for (p = 1; p <= (s === v.start ? v.place - 1 : 6); p++) if (made(s, p)) list.push(made(s, p));
      var before = k ? list.filter(function (x) { return x === k; }).length : 0;
      if (k) list.push(k);
      return { which: k, before: before, found: list.filter(function (x, i) { return list.indexOf(x) === i; }).length, say: !k ? "full" : before ? "seen" : "fresh" };
    },
    draw: function (v, m, t) {
      var h = HEXANES[v.start - 1], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], d = h.way[v.place - 1] * Math.PI / 180;
      var at = h.at.map(function (p) { return [150 + L * p[0], 122 - L * p[1]]; }), q = at[v.place - 1];
      function line(a, b, more) { return "<line " + more + ' x1="' + t.f2(a[0]) + '" y1="' + t.f2(a[1]) + '" x2="' + t.f2(b[0]) + '" y2="' + t.f2(b[1]) + '"/>'; }
      function ball(p, r, hex, words) {
        return "<circle " + ink("fill", hex) + ' cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="' + r + '"/><text class="num" text-anchor="middle" style="fill:var(--paper, #fff)" x="' +
          t.f2(p[0]) + '" y="' + t.f2(p[1] + 4) + '">' + words + "</text>";
      }
      h.bonds.forEach(function (b) { out.push(line(at[b[0]], at[b[1]], 'class="axis" stroke-width="2"')); });
      if (m.which) {
        var e = [q[0] + L * Math.cos(d), q[1] - L * Math.sin(d)];
        out.push(line(q, e, 'stroke-width="4" ' + ink("stroke", NEW)), ball(e, 10, NEW, "+"));
      }
      at.forEach(function (p, i) { out.push(ball(p, i === v.place - 1 ? 11 : 8, i === v.place - 1 ? NEW : MARK, i + 1)); });
      out.push('<text class="lab" x="150" y="' + (H - 9) + '" text-anchor="middle">' + h.name + "</text>");
      HEPTANES.forEach(function (x, i) {
        var on = i === m.which - 1, y = 26 + 25 * i;
        if (on) out.push('<rect x="284" y="' + (y - 16) + '" width="152" height="22" rx="4" fill-opacity="0.18" ' + ink("fill", NEW) + "/>");
        out.push('<text class="num" x="290" y="' + y + '">' + (i + 1) + "</text>", '<text class="lab" x="306" y="' + y + '">' + x[0].replace("2-2-3-", "2,2,3-").replace(/^(\d)-(\d)-/, "$1,$2-") + "</text>");
      });
      return out.join("");
    },
  };
})());

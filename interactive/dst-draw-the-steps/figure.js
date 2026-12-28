/* T2, chapter 9: the steps of a whole column. A boiling feed with one half of A, a curve with one alpha, two operating lines, and the heat of 32 kJ for each mole of vapour. */
chbFigure("dst-draw-the-steps", (function () {
  var W = 440, H = 318, SIDE = 230, TOP = 40, LEFT = 44, FEED = 0.5, MOST = 400;

  function rich(x, a) { return a * x / (1 + (a - 1) * x); }
  function poor(y, a) { return y / (a - (a - 1) * y); }
  function column(v) {
    var least = (v.d - rich(FEED, v.a)) / (rich(FEED, v.a) - FEED), high = (v.r * FEED + v.d) / (v.r + 1), slope = (high - v.b) / (FEED - v.b);
    var y = v.d, before = v.d, x, floors = [], feed = null, count = null;
    while (floors.length < MOST) {
      x = poor(y, v.a);
      floors.push([x, y]);
      if (x <= v.b) { count = floors.length - 1 + (before - v.b) / (before - x); break; }
      if (feed === null && x <= FEED) { feed = floors.length; }
      y = feed === null ? (v.r * x + v.d) / (v.r + 1) : v.b + slope * (x - v.b);
      before = x;
      if (v.r <= least && floors.length >= 40) { break; }
    }
    return { least: Math.max(least, 0), high: high, floors: floors, feed: count === null ? null : feed || floors.length, count: count };
  }
  function line(kind, a, b, c, d) { return '<line class="' + kind + '" x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '"/>'; }
  function text(kind, x, y, s, side) { return '<text class="' + kind + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '">' + s + "</text>"; }
  function across(x) { return LEFT + SIDE * x; }
  function up(y) { return TOP + SIDE * (1 - y); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = column(v), say = c.count === null ? "none" : v.r < 1.15 * c.least ? "near" : v.r > 3 * c.least ? "much" : "good";
      return { n: c.count, feed: c.feed, least: c.least, heat: 32 * (FEED - v.b) / (v.d - v.b) * (v.r + 1), say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", c = column(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d = [], base = TOP + SIDE;
      for (k = 0; k <= 10; k += 2) {
        out.push(line("grid", across(k / 10), TOP, across(k / 10), base), line("grid", LEFT, up(k / 10), LEFT + SIDE, up(k / 10)));
        out.push(text("num", across(k / 10), base + 15, t.num(k / 10, k % 10 ? 1 : 0)), text("num", LEFT - 5, up(k / 10) + 4, t.num(k / 10, k % 10 ? 1 : 0), "end"));
      }
      out.push(line("axis", LEFT, TOP, LEFT, base), line("axis", LEFT, base, LEFT + SIDE, base), line("axis", LEFT, base, LEFT + SIDE, TOP));
      for (k = 0; k <= 60; k++) { d.push(across(k / 60).toFixed(1) + " " + up(rich(k / 60, v.a)).toFixed(1)); }
      out.push('<path class="path" fill="none" d="M' + d.join("L") + '"/>');
      out.push(line("ref", across(v.d), up(v.d), across(FEED), up(c.high)), line("ref", across(v.b), up(v.b), across(FEED), up(c.high)), line("ref", across(FEED), up(FEED), across(FEED), up(c.high)));
      d = [across(v.d).toFixed(1) + " " + up(v.d).toFixed(1)];
      c.floors.forEach(function (p, i) {
        var next = c.floors[i + 1];
        d.push(across(p[0]).toFixed(1) + " " + up(p[1]).toFixed(1), across(p[0]).toFixed(1) + " " + up(next ? next[1] : c.count === null ? p[1] : p[0]).toFixed(1));
      });
      out.push('<path class="axis" fill="none" d="M' + d.join("L") + '"/>');
      [v.d, FEED, v.b].forEach(function (x) { out.push('<circle class="dot" r="3.5" cx="' + across(x).toFixed(1) + '" cy="' + up(x).toFixed(1) + '"/>'); });
      out.push(text("lab", LEFT - 28, 20, vi ? "y, phần mol của A trong hơi" : "y, share of A in the vapour", "start"), text("lab", LEFT + SIDE / 2, base + 38, vi ? "x, phần mol của A trong chất lỏng" : "x, share of A in the liquid"));
      [[325, vi ? "số bậc" : "stages", c.count === null ? 1 : Math.min(c.count / 40, 1), c.count === null ? "∞" : t.num(c.count, 1)],
        [395, vi ? "nhiệt, kJ" : "heat, kJ", m.heat / 145, t.num(m.heat, 0)]].forEach(function (b) {
        out.push('<rect class="fill-soft" x="' + (b[0] - 16) + '" y="' + (base - 200 * b[2]).toFixed(1) + '" width="32" height="' + (200 * b[2]).toFixed(1) + '"/>');
        out.push(line("axis", b[0] - 26, base, b[0] + 26, base), text("lab", b[0], base + 18, b[1]), text("num", b[0], base - 200 * b[2] - 6, b[3]));
      });
      return out.join("");
    },
  };
})());

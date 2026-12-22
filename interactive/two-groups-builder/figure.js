/* F4, chapter 10: two equal groups on six corners, 15 drawings in three heaps. The numbers are in figure.yaml. The still
   twin is figs/F4/f4-10-two-groups-builder.py. */
chbFigure("two-groups-builder", (function () {
  var W = 400, H = 250, COLOUR = ["#B45309", "#0F6868", "#1D4ED8"], PAIRS = [], a, b;
  for (a = 0; a < 6; a++) for (b = a + 1; b < 6; b++) PAIRS.push([a, b]);

  function heap(p) { return Math.min(p[1] - p[0], 6 - p[1] + p[0]) - 1; }     // 0, 1, 2: steps along the ring minus one
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function at(x, y, k, r) { var t = (-90 + 60 * k) * Math.PI / 180; return [x + r * Math.cos(t), y + r * Math.sin(t)]; }
  function line(p, q, w) {
    return '<line class="axis" stroke-width="' + w + '" x1="' + p[0].toFixed(1) + '" y1="' + p[1].toFixed(1) + '" x2="' + q[0].toFixed(1) + '" y2="' + q[1].toFixed(1) + '"/>';
  }
  function ring(x, y, r, pair, w) {
    var out = [], k, p, q, s = 0.17;
    for (k = 0; k < 6; k++) {
      p = at(x, y, k, r); q = at(x, y, k + 1, r);
      out.push(line(p, q, w));
      if (k % 2 === 0) out.push(line([p[0] + s * (x - p[0]) + 0.06 * (q[0] - p[0]), p[1] + s * (y - p[1]) + 0.06 * (q[1] - p[1])],
        [q[0] + s * (x - q[0]) - 0.06 * (q[0] - p[0]), q[1] + s * (y - q[1]) - 0.06 * (q[1] - p[1])], w));
    }
    pair.forEach(function (n) {
      p = at(x, y, n, 1.5 * r);
      out.push(line(at(x, y, n, r), p, w));
      out.push('<circle ' + ink("fill", COLOUR[heap(pair)]) + ' cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + (0.26 * r).toFixed(1) + '"/>');
    });
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = [0, 0, 0], i;
      for (i = 0; i < v.k; i++) n[heap(PAIRS[i])]++;
      return { ortho: n[0], meta: n[1], para: n[2],
        say: v.k === 0 ? "start" : v.k === 15 ? "done" : n[heap(PAIRS[v.k - 1])] === 1 ? "first" : "again" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n = [0, 0, 0];
      var now = v.k ? PAIRS[v.k - 1] : null, h = now ? heap(now) : -1;
      out.push(now ? ring(60, 125, 28, now, 1.6) : "");
      if (now) out.push('<text class="lab" text-anchor="middle" x="60" y="200">' + (now[0] + 1) + (t.lang === "vi" ? " và " : " and ") + (now[1] + 1) + "</text>");
      ["ortho", "meta", "para"].forEach(function (word, i) {
        var y = 6 + 81 * i;
        out.push('<rect rx="5" fill="none" stroke-width="' + (i === h ? 2.2 : 0.9) + '" ' + ink("stroke", COLOUR[i]) + ' x="122" y="' + y + '" width="272" height="75"/>');
        out.push('<text class="lab" ' + ink("fill", COLOUR[i]) + ' x="130" y="' + (y + 16) + '">' + word + "</text>");
      });
      PAIRS.slice(0, v.k).forEach(function (p) {
        var i = heap(p);
        out.push(ring(148 + 43 * n[i]++, 6 + 81 * i + 46, 11, p, 1));
      });
      return out.join("");
    },
  };
})());

/* F3, chapter 6: two doubts as two sides. The corner is square when the causes are separate, and it opens or folds when
   they are shared. The still picture is figs/F3/f3-06-right-angle.py. */
chbFigure("right-angle", (function () {
  var W = 400, H = 230, READ = "#4C7391", MEAN = "#B3471B", SPREAD = "#5B3E8C", UNIT = 24, X0 = 130, Y0 = 188;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function line(p, q, c, w) {
    return '<line x1="' + p[0].toFixed(1) + '" y1="' + p[1].toFixed(1) + '" x2="' + q[0].toFixed(1) + '" y2="' + q[1].toFixed(1) + '" style="' + ink("stroke", c) + '" stroke-width="' + w + '" stroke-linecap="round"/>';
  }
  function word(x, y, c, s, side) {
    return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="' + ink("fill", c) + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = v.shared / 100, sum = v.first * v.first + v.second * v.second;
      var say = v.shared === 0 ? "square" : v.shared === 100 ? "line" : v.shared === -100 ? "fold" : v.shared > 0 ? "opens" : "closes";
      return { total: Math.sqrt(Math.max(0, sum + 2 * v.first * v.second * r)), separate: Math.sqrt(sum), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], r = v.shared / 100, up = Math.sqrt(1 - r * r);
      var a = [X0, Y0], b = [X0 + UNIT * v.first, Y0], c = [b[0] + UNIT * v.second * r, Y0 - UNIT * v.second * up];
      var end = [X0 + UNIT * v.first, Y0 - UNIT * v.second];
      out.push('<circle fill="none" class="grid" cx="' + b[0].toFixed(1) + '" cy="' + Y0 + '" r="' + (UNIT * v.second).toFixed(1) + '" stroke-dasharray="2 4"/>');
      if (v.shared !== 0) out.push('<line class="axis" x1="' + a[0] + '" y1="' + a[1] + '" x2="' + end[0].toFixed(1) + '" y2="' + end[1].toFixed(1) + '" stroke-dasharray="3 4"/>');
      out.push(line(a, b, READ, 4), line(b, c, MEAN, 4), line(a, c, SPREAD, 3));
      if (v.shared === 0 && v.second > 0.6 && v.first > 0.6) out.push('<path class="axis" fill="none" d="M' + (b[0] - 10) + " " + Y0 + "v-10h10" + '"/>');
      out.push(word((a[0] + b[0]) / 2, Y0 + 20, READ, t.num(v.first, 1) + " g"));
      out.push(word(Math.min(W - 40, (b[0] + c[0]) / 2 + 10), (b[1] + c[1]) / 2 - 6, MEAN, t.num(v.second, 1) + " g", "start"));
      out.push(word(12, 24, SPREAD, (t.lang === "vi" ? "tất cả: " : "together: ") + t.num(m.total, 2) + " g", "start"));
      return out.join("");
    },
  };
})());

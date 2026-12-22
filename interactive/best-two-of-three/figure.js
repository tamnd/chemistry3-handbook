/* F3, chapter 10: up to twenty simulated sets of three readings around the truth, 0. The sets are those of the still picture
   (figs/F3/f3-10-best-two-of-three.py draws them with a fixed seed and compares them with this list). The colours are those of the
   chapter (figs/F3/_f3_10.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("best-two-of-three", (function () {
  var READ = "#4C7391", FAR = "#B3471B", W = 400, H = 330, TOP = 24, STEP = 13.4, BASE = 296, MID = 200, UNIT = 66;
  var SETS = [[-1.6, 0.4, 1.6], [-1, -0.6, 1], [0, 0.7, 2.4], [-1.2, 0.6, 0.9], [0.6, 1.1, 1.1], [-1.3, -1, 0.4], [-0.7, -0.6, 0.3],
    [0.9, 1.6, 2.1], [-0.9, -0.3, -0.3], [-0.5, 0.2, 0.5], [-1.1, -0.4, 0.1], [-0.5, 1.4, 1.5], [0.2, 0.3, 0.6],
    [-1.1, -0.6, 0.6], [-1.1, -1.1, 0.5], [0, 0.7, 1.7], [-1.5, -0.1, 0.3], [-0.8, -0.8, 1], [-0.7, -0.7, 0.1],
    [-0.6, 0.2, 0.5]];

  function X(v) { return MID + UNIT * v; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function round(v, k) { return Math.round(v * k) / k; }
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="middle">' + s + "</text>"; }

  /* the readings of a set are in order; the odd one is the one on the side of the larger gap */
  function split(s) {
    var low = s[1] - s[0] < s[2] - s[1];
    return { kept: low ? [s[0], s[1]] : [s[1], s[2]], odd: low ? s[2] : s[0], all: (s[0] + s[1] + s[2]) / 3 };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.n), pair = 0, all = 0, wins = 0;
      SETS.slice(0, n).forEach(function (s) {
        var p = split(s), m = (p.kept[0] + p.kept[1]) / 2;
        pair += m * m;
        all += p.all * p.all;
        if (Math.abs(p.all) < Math.abs(m)) wins++;
      });
      return { pair: round(Math.sqrt(pair / n), 100), all: round(Math.sqrt(all / n), 100), wins: wins, sets: n, say: "all" };
    },
    draw: function (v, m, t) {
      var out = [], n = Math.round(v.n), k;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<line class="ref" x1="' + MID + '" y1="' + (TOP - 4) + '" x2="' + MID + '" y2="' + BASE + '"/>');
      out.push(text("lab", MID, TOP - 9, t.lang === "vi" ? "giá trị thật" : "truth"));
      SETS.slice(0, n).forEach(function (s, i) {
        var p = split(s), y = TOP + STEP * (i + 0.5), a = X(p.all), b = X((p.kept[0] + p.kept[1]) / 2), same = p.kept[0] === p.kept[1] ? 1.5 : 0;
        out.push('<line class="grid" x1="' + X(-2.6) + '" y1="' + t.f2(y) + '" x2="' + X(2.6) + '" y2="' + t.f2(y) + '"/>');
        p.kept.forEach(function (r, j) {
          out.push('<circle cx="' + t.f2(X(r) + (2 * j - 1) * same) + '" cy="' + t.f2(y) + '" r="3.2" style="' + ink("fill", READ) + '"/>');
        });
        out.push('<circle cx="' + t.f2(X(p.odd)) + '" cy="' + t.f2(y) + '" r="3.2" fill="none" stroke-width="1.3" style="' + ink("stroke", READ) + '"/>');
        out.push('<line x1="' + t.f2(b) + '" y1="' + t.f2(y - 5.6) + '" x2="' + t.f2(b) + '" y2="' + t.f2(y + 5.6) + '" stroke-width="2.6" style="' + ink("stroke", FAR) + '"/>');
        out.push('<path d="M' + t.f2(a) + " " + t.f2(y - 0.6) + "L" + t.f2(a - 3.4) + " " + t.f2(y + 5.4) + "L" + t.f2(a + 3.4) + " " + t.f2(y + 5.4) + 'Z" style="fill:var(--ink, #1a1a1a)"/>');
      });
      out.push('<line class="axis" x1="' + X(-2.6) + '" y1="' + BASE + '" x2="' + X(2.6) + '" y2="' + BASE + '"/>');
      for (k = -2; k <= 2; k++) {
        out.push('<line class="tick" x1="' + X(k) + '" y1="' + BASE + '" x2="' + X(k) + '" y2="' + (BASE + 5) + '"/>');
        out.push(text("num", X(k), BASE + 20, t.num(k, 0)));
      }
      return out.join("");
    },
  };
})());

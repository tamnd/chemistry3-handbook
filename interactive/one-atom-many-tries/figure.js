/* P10, chapter 12: one atom goes from touch to touch along a channel; see figure.yaml. The still picture is figs/P10/p10-12-single.py (many). */
chbFigure("one-atom-many-tries", (function () {
  var W = 420, H = 250, TEAL = "#0F6868", GREY = "#6B7280", RED = "#BE123C", GOLD = "#E0AC2B";
  // for each of the first twelve touches the time on the wall and the time in the gas after it, in units of the mean time in the gas (chance numbers)
  var WAY = [[4.73, 1.73], [1.99, 0.3], [0, 1.09], [1.91, 1.43], [1.4, 1.47], [0.96, 1.62], [3.93, 0.53], [2.32, 1.15], [0.64, 0.81], [4.91, 0.31], [4.88, 1.16], [5.58, 0.41]];
  var N = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 20, 50, 100, 200, 500, 1000];
  var SHARE = [73.3, 76.8, 68.3, 65.5, 62.5, 59, 64.6, 64.9, 63.9, 68.6, 70.5, 73.5, 74.9, 72.8, 75, 74.6, 74.8, 75.2];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function box(x, y, w, h, hex, full) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" style="stroke-width:1;fill-opacity:' + full + ";" + ink("fill", hex) + ";" + ink("stroke", hex) + '"/>'; }
  function line(a, b, x, y, hex, w, dash) { return '<line x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + x.toFixed(1) + '" y2="' + y.toFixed(1) + '" style="stroke-width:' + w + (dash ? ";stroke-dasharray:4 3" : "") + ";" + ink("stroke", hex) + '"/>'; }
  function text(x, y, s, a) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function px(n) { return 60 + 340 * Math.log(n) / Math.log(1000); }
  function py(s) { return 226 - 1.2 * (s - 40) * 1.4; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.min(Math.max(Math.round(v.step), 1), N.length) - 1;
      return { touches: N[k], share: SHARE[k], say: N[k] < 13 ? (k === 0 ? "one" : "jumps") : N[k] < 100 ? "calmer" : "rest" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x = 20, scale = 380 / 45.27, k, n = Math.min(m.touches, 12), last = 20;
      out.push(text(20, 16, vi ? "12 lần chạm đầu tiên" : "the first twelve touches", "start"));
      out.push(box(20, 60, 380, 8, GOLD, 0.6));
      for (k = 0; k < n; k += 1) {
        var a = WAY[k][0] * scale, b = WAY[k][1] * scale;
        out.push(box(x, 50, Math.max(a, 0.8), 10, TEAL, 0.6));
        out.push('<path d="M' + (x + a).toFixed(1) + " 50 q " + (b / 2).toFixed(1) + " -44 " + b.toFixed(1) + ' 0" style="fill:none;stroke-width:1.2;' + ink("stroke", GREY) + '"/>');
        last = x + a / 2;
        x += a + b;
      }
      out.push('<circle cx="' + last.toFixed(1) + '" cy="46" r="5" style="' + ink("fill", TEAL) + '"/>');
      // the share so far
      out.push(line(60, 226, 400, 226, GREY, 1.2), line(60, 226, 60, 112, GREY, 1.2), line(60, py(75), 400, py(75), RED, 1.2, true));
      [1, 10, 100, 1000].forEach(function (j) { out.push(text(px(j).toFixed(1), 242, String(j))); });
      [40, 60, 80, 100].forEach(function (j) { out.push(text(54, (py(j) + 4).toFixed(1), String(j), "end")); });
      out.push(text(20, 98, vi ? "phần thời gian nằm trên thành (%), theo số lần chạm" : "share of the time on the wall (%), against the touches", "start"));
      for (k = 0; k < N.length && N[k] <= m.touches; k += 1) {
        if (k > 0) out.push(line(px(N[k - 1]), py(SHARE[k - 1]), px(N[k]), py(SHARE[k]), TEAL, 1.6));
        out.push('<circle cx="' + px(N[k]).toFixed(1) + '" cy="' + py(SHARE[k]).toFixed(1) + '" r="2.6" style="' + ink("fill", TEAL) + '"/>');
      }
      return out.join("");
    },
  };
})());

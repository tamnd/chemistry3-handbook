/* A1, chapter 12: the four points of the example on the plot of Gran, with an error of the meter; see figure.yaml.
   The still picture is figs/A1/a1-12-gran-line.py. */
chbFigure("gran-slider", (function () {
  var W = 400, H = 260, L = 50, R = 386, T = 24, B = 214, DATA = [[12, 4.936], [14, 5.128], [16, 5.362], [18, 5.714]], LINE = "#0F766E", END = "#B45309";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function stroke(hex, w, dash, pts) { return '<path fill="none" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="6 4"' : "") + " " + ink("stroke", hex) + ' d="' + pts.map(function (p, i) { return (i ? "L" : "M") + p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("") + '"/>'; }
  function dot(x, y, r, hex, open) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" ' + (open ? 'class="bg" stroke-width="1.8" ' + ink("stroke", hex) : ink("fill", hex)) + "/>"; }
  function X(v) { return L + (R - L) * (v - 10) / 14; }
  function Y(y) { return B - (B - T) * y / 240; }
  function points(v) {
    return DATA.map(function (d, i) { var p = 7 + (d[1] - 7) * v.slope / 100 + v.zero + (i === 0 ? v.one : 0); return [d[0], d[0] * Math.pow(10, 6 - p)]; });
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var use = points(v).slice(v.cover), n = use.length, mx = 0, my = 0, up = 0, low = 0, b, end;
      use.forEach(function (q) { mx += q[0] / n; my += q[1] / n; });
      use.forEach(function (q) { up += (q[0] - mx) * (q[1] - my); low += (q[0] - mx) * (q[0] - mx); });
      b = up / low; end = mx - my / b;
      var slope = v.slope !== 100, one = v.one !== 0 && v.cover === 0;
      return { end: end, away: end - 20, pk: 6 - Math.log(-b) / Math.LN10, steep: b,
        say: slope && one ? "mixed" : slope ? "slope" : one ? "lever" : v.zero !== 0 ? "turn" : v.one !== 0 ? "covered" : "exact" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [0, 60, 120, 180, 240].forEach(function (y) { out.push(line(y ? "grid" : "axis", L, Y(y), R, Y(y)), text("num", L - 6, Y(y) + 4, y, "end")); });
      [10, 12, 14, 16, 18, 20, 22, 24].forEach(function (x) { out.push(line("grid", X(x), T, X(x), B), text("num", X(x), B + 15, x)); });
      out.push(line("axis", L, T, L, B), text("lab", (L + R) / 2, H - 12, vi ? "base đã thêm, mL" : "base added, mL"), text("lab", L - 40, 13, "V · 10^(\u2212pH), 10\u207B\u2076 mL", "start"));
      var x0 = Math.max(10, m.end + 240 / m.steep);
      out.push(stroke(LINE, 2.4, false, [[X(x0), Y(m.steep * (x0 - m.end))], [X(m.end), Y(0)]]));
      points(v).forEach(function (q, i) { out.push(dot(X(q[0]), Y(Math.min(240, q[1])), 5, i < v.cover ? "#9CA3AF" : LINE, i < v.cover)); });
      out.push(line("ref", X(20), B - 26, X(20), B), dot(X(m.end), Y(0), 6, END, true));
      out.push(text("lab", X(m.end) + 6, B - 32, (vi ? m.end.toFixed(2).replace(".", ",") : m.end.toFixed(2)) + " mL", "start"));
      return out.join("");
    }
  };
})());

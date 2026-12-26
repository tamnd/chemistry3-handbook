/* M1, chapter 9: a chain grows by lot, and its end chooses the wheel; see figure.yaml. */
chbFigure("which-goes-next", (function () {
  var W = 460, H = 270, ONE = "#1D4ED8", TWO = "#B45309", RED = "#BE123C";
  var PAIRS = [[4, 0.25], [0.1, 0.1], [1, 1]];
  var LOTS = [0.4, 0.04, 0.36, 0.46, 0.77, 0.35, 0.39, 0.99, 0.69, 0.24, 0.73, 0.45, 0.83, 0.12, 0.57, 0.84, 0.35, 0.06, 0.07, 0.59, 0.75, 0.99, 0.63, 0.72];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(x1, y1, x2, y2, extra) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' + (extra || "") + "/>"; }
  function bead(x, y, kind) {
    var c = ' cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '"';
    if (kind === "a") return "<circle" + c + ' r="6" ' + ink("fill", ONE) + "/>";
    return "<circle" + c + ' r="5.2" fill="var(--paper, #fff)" stroke-width="1.8" ' + ink("stroke", TWO) + "/><circle" + c + ' r="1.8" ' + ink("fill", TWO) + "/>";
  }
  function part(x, y, r, from, to, hex) {
    var a = 2 * Math.PI * from, b = 2 * Math.PI * to;
    return '<path d="M' + x + " " + y + "L" + (x + r * Math.sin(a)).toFixed(2) + " " + (y - r * Math.cos(a)).toFixed(2) + "A" + r + " " + r + " 0 " + (to - from > 0.5 ? 1 : 0) + " 1 " +
      (x + r * Math.sin(b)).toFixed(2) + " " + (y - r * Math.cos(b)).toFixed(2) + 'Z" fill-opacity="0.45" stroke-width="1" ' + ink("fill", hex) + "/>";
  }
  function chance(pair, end) { var p = PAIRS[pair - 1]; return end === "a" ? p[0] / (p[0] + 1) : 1 / (1 + p[1]); }
  function grow(v) {
    var s = "a", k;
    for (k = 0; k < v.step; k++) s += LOTS[k] < chance(v.pair, s[s.length - 1]) ? "a" : "b";
    return s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = grow(v), k, a = 0, n = 1;
      for (k = 0; k < s.length; k++) { if (s[k] === "a") a++; if (k && s[k] !== s[k - 1]) n++; }
      return { next: Math.round(1e6 * chance(v.pair, s[s.length - 1])) / 1e4, units: a, runs: n, say: v.step === 0 ? "start" : ["same", "other", "equal"][v.pair - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', s = grow(v), k, p, x = 22, gap = 16.6, end = s[s.length - 1];
      var names = ["r₁ = " + t.num(4, 0) + ", r₂ = " + t.num(0.25, 2), "r₁ = r₂ = " + t.num(0.1, 1), "r₁ = r₂ = " + t.num(1, 0)];
      out += text(22, 24, names[v.pair - 1], "start") + text(W - 22, 24, vi ? "trong hỗn hợp: số A bằng số B" : "in the mixture: as many A as B", "end");
      for (k = 0; k < s.length; k++) if (k) out += line(x + gap * (k - 1), 56, x + gap * k, 56, ' stroke-width="1.4" ' + ink("stroke", "#1F2328"));
      for (k = 0; k < s.length; k++) out += bead(x + gap * k, 56, s[k]);
      out += '<circle cx="' + (x + gap * (s.length - 1)).toFixed(1) + '" cy="56" r="10" fill="none" stroke-width="1.8" ' + ink("stroke", RED) + "/>";
      ["a", "b"].forEach(function (kind, j) {
        var cx = 120 + 220 * j, on = kind === end, r = 56, cy = 172;
        p = chance(v.pair, kind);
        out += '<g opacity="' + (on ? 1 : 0.35) + '">' + part(cx, cy, r, 0, p, ONE) + part(cx, cy, r, p, 1, TWO);
        out += text(cx, 100, vi ? "nếu đầu mạch là " + kind.toUpperCase() : "if the end is " + kind.toUpperCase());
        out += text(cx + 34 * Math.sin(Math.PI * p), cy + 5 - 34 * Math.cos(Math.PI * p), "A") + text(cx - 34 * Math.sin(Math.PI * p), cy + 5 + 34 * Math.cos(Math.PI * p), "B");
        out += text(cx, 252, "A: " + t.num(100 * p, 0) + " %") + "</g>";
        if (on) out += '<path d="M' + (cx - 6) + " 106L" + (cx + 6) + " 106L" + cx + ' 116Z" ' + ink("fill", RED) + "/>";
      });
      return out;
    },
  };
})());

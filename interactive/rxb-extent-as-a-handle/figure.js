/* T1, chapter 4: one handle for the extent of N2 + 3 H2 -> 2 NH3, and the flows that leave the box; see figure.yaml. */
chbFigure("rxb-extent-as-a-handle", (function () {
  var W = 460, H = 262, FLOOR = 214, K = 0.6;
  /* Name in English and in Vietnamese, the flow that goes in, the number in the equation, the colour. */
  var GAS = [["nitrogen", "nitơ", 100, -1, "#465B73"], ["hydrogen", "hydrogen", 240, -3, "#9D174D"], ["ammonia", "ammonia", 0, 2, "#4D7C0F"]];
  function out(g, x) { return g[2] + g[3] * x; }
  function text(x, y, s, cls, side) { return '<text class="' + (cls || "num") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = GAS.map(function (g) { return out(g, v.x); });
      return { n2: n[0], h2: n[1], nh3: n[2], all: n[0] + n[1] + n[2], hydrogen: 2 * n[1] + 3 * n[2], say: v.x === 0 ? "none" : v.x < 80 ? "some" : "end" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', a = -Math.PI / 2 + 2 * Math.PI * v.x / 80, cx = 72, cy = 128, r = 40;
      s += '<circle class="axis" cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="none" style="fill:none;stroke-width:2"/><circle cx="' + cx + '" cy="' + cy + '" r="4" fill="#6B7280"/>';
      s += '<line class="axis" x1="' + cx + '" y1="' + cy + '" x2="' + t.f2(cx + r * Math.cos(a)) + '" y2="' + t.f2(cy + r * Math.sin(a)) + '" style="stroke-width:3"/>';
      s += '<circle cx="' + t.f2(cx + r * Math.cos(a)) + '" cy="' + t.f2(cy + r * Math.sin(a)) + '" r="8" fill="#6B7280"/>';
      s += text(cx, 62, vi ? "một tay quay" : "one handle", "lab") + text(cx, 196, vi ? "độ tiến triển: " + t.num(v.x, 0) : "extent: " + t.num(v.x, 0), "lab");
      s += '<line class="axis" x1="150" x2="446" y1="' + FLOOR + '" y2="' + FLOOR + '" style="stroke-width:1.2"/>';
      GAS.forEach(function (g, k) {
        var x = 166 + 98 * k, n = out(g, v.x), h = K * n, full = K * Math.max(g[2], out(g, 80));
        s += '<rect x="' + x + '" y="' + (FLOOR - full) + '" width="62" height="' + full + '" fill="none" stroke="#6B7280" stroke-width="1" stroke-dasharray="3 3"/>';
        s += '<rect x="' + x + '" y="' + t.f2(FLOOR - h) + '" width="62" height="' + t.f2(h) + '" fill="' + g[4] + '" fill-opacity="0.45" stroke="' + g[4] + '" stroke-width="1.2"/>';
        s += text(x + 31, FLOOR - full - 26, g[vi ? 1 : 0], "lab") + text(x + 31, FLOOR - full - 10, t.num(n, 0), "lab");
        s += text(x + 31, FLOOR + 16, g[3] > 0 ? "+" + g[3] : "−" + -g[3]);
      });
      s += text(298, FLOOR + 36, vi ? "thay đổi khi độ tiến triển tăng 1; mọi số đều tính bằng mol/s" : "change for each step of the extent; all numbers in mol/s");
      return s;
    },
  };
})());

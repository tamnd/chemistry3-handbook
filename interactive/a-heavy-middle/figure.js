/* E4, chapter 1: the turning number of a ball with a core, against the share of the mass in the core; see figure.yaml. */
chbFigure("a-heavy-middle", (function () {
  var W = 460, H = 270, ROCK = "#3F7D4E", IRON = "#6D4AA8", MELT = "#C2570C";
  var Q = 3481 / 6371, Q3 = Q * Q * Q, Q5 = Q3 * Q * Q, MEAN = 5513, TURN = 0.3307;
  function turning(x) { return 0.4 * (x * Q * Q + (1 - x) * (1 - Q5) / (1 - Q3)); }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function px(s) { return 232 + (s - 15) * 4.6; }                                  // share in percent
  function py(k) { return 214 - (k - 0.25) * 1100; }                               // turning number
  function line(a, b, c, d, hex, dash) {
    return '<path d="M' + a.toFixed(1) + " " + b.toFixed(1) + "L" + c.toFixed(1) + " " + d.toFixed(1) + '" style="fill:none;stroke:' + hex + ";stroke-width:" + (dash ? 1.4 : 1) + (dash ? ";stroke-dasharray:5 4" : "") + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.share / 100, k = turning(x);
      return { turning: k, core: MEAN * x / Q3, mantle: MEAN * (1 - x) / (1 - Q3),
        say: v.share < 20 ? "even" : k > 0.3325 ? "more" : k > 0.3290 ? "earth" : "past" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', s, k, d = "", R = 78, cx = 96, cy = 132;
      function ball(r, hex, dense) {
        return '<circle cx="' + cx + '" cy="' + cy + '" r="' + r.toFixed(1) + '" style="fill:' + hex + ";fill-opacity:" + Math.min(0.92, 0.06 + dense / 21000).toFixed(3) + ";stroke:" + ink(hex) + ';stroke-width:1.6"/>';
      }
      out += ball(R, ROCK, m.mantle) + '<circle cx="' + cx + '" cy="' + cy + '" r="' + (R * Q).toFixed(1) + '" style="fill:var(--paper, #fff);stroke:none"/>' + ball(R * Q, IRON, m.core);
      out += text("lab", cx, 30, vi ? "đậm màu hơn: đặc hơn" : "darker: denser");
      out += text("lab", cx, 240, vi ? "cỡ của lõi không đổi" : "the size of the core stays");
      for (s = 20; s <= 60; s += 10) out += line(px(s), py(0.25), px(s), py(0.41), "var(--rule, #9aa3af)") + text("num", px(s), 230, s);
      for (k = 0; k < 4; k++) out += line(px(15), py(0.25 + 0.05 * k), px(61), py(0.25 + 0.05 * k), "var(--rule, #9aa3af)") + text("num", px(15) - 5, py(0.25 + 0.05 * k) + 4, (0.25 + 0.05 * k).toFixed(2), "end");
      out += text("axis", px(38), 250, vi ? "% khối lượng trong lõi" : "% of the mass in the core") + text("axis", px(15) - 34, 30, vi ? "số quay" : "turning number", "start");
      out += line(px(15), py(TURN), px(61), py(TURN), ink(MELT), true) + text("lab", px(61), py(TURN) - 6, vi ? "Trái Đất 0.3307" : "Earth 0.3307", "end");
      for (s = 17; s <= 60; s += 1) d += (s > 17 ? "L" : "M") + t.f2(px(s)) + " " + t.f2(py(turning(s / 100)));
      out += '<path d="' + d + '" style="fill:none;stroke:' + ink(IRON) + ';stroke-width:2.2"/>';
      return out + '<rect x="' + (px(v.share) - 5).toFixed(1) + '" y="' + (py(m.turning) - 5).toFixed(1) + '" width="10" height="10" style="fill:' + ink(IRON) + '"/>';
    }
  };
})());

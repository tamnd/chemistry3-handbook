/* P5, chapter 6: the H atoms of water are pulled out and let go; see figure.yaml. PLACE has the three dances in cm-1: bend, in step,
   against each other. WAY has the change of the left bond, the right bond and the angle (as a length, in pm) in each dance, and BACK
   turns such changes into dances. The energy of a dance goes with its place times the square of its size. */
chbFigure("normal-modes-by-hand", (function () {
  var W = 460, H = 330, SHAKE = "#C2410C", TURN = "#0F766E", GREY = "#64748B", BOND = 95.8, HALF = 52.25 * Math.PI / 180, BEAT = 2 * Math.PI * 2.99792458e-5, SPAN = 340;
  var PLACE = [1594.53697119, 3656.66287284, 3755.79470114];
  var WAY = [[0.100124235091, 4.89361455781, 4.90124950549], [0.100124235091, 4.89361455781, -4.90124950549], [15.0064133252, -0.704103794713, 0]];
  var BACK = [[0.00478942420644, 0.00478942420644, 0.0665742641815], [0.102075971996, 0.102075971996, -0.00136212143379], [0.102014802438, -0.102014802438, 0]];
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function ball(x, y, r, name, fill) { return '<circle cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '" r="' + r + '" style="fill:' + fill + ';stroke:#1F2328;stroke-width:1.4"/>' + (name ? '<text x="' + x.toFixed(1) + '" y="' + (y + 4.5).toFixed(1) + '" text-anchor="middle" style="font:13px serif;fill:#1F2328">' + name + "</text>" : ""); }
  function dances(v) {
    var s = [v.left, v.right, BOND * v.open * Math.PI / 180];
    return BACK.map(function (r) { return r[0] * s[0] + r[1] * s[1] + r[2] * s[2]; });
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = dances(v).map(function (q, n) { return PLACE[n] * q * q; }), all = e[0] + e[1] + e[2], n;
      if (!all) return { bend: 0, step: 0, against: 0, say: "rest" };
      e = e.map(function (x) { return 100 * x / all; });
      n = e[0] > 97 ? "bend" : e[1] > 97 ? "step" : e[2] > 97 ? "against" : "mix";
      return { bend: e[0], step: e[1], against: e[2], say: n };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', q = dances(v), ox = 82, oy = 50, i;
      [-1, 1].forEach(function (s) {
        var rest = [ox + s * 56 * Math.sin(HALF), oy + 56 * Math.cos(HALF)], a = HALF + v.open * Math.PI / 360, r = 56 * (1 + 2.5 * (s < 0 ? v.left : v.right) / BOND);
        var now = [ox + s * r * Math.sin(a), oy + r * Math.cos(a)];
        out += '<path d="M' + ox + " " + oy + "L" + t.f2(now[0]) + " " + t.f2(now[1]) + '" style="stroke:' + ink(GREY) + ';stroke-width:4"/>';
        out += ball(now[0], now[1], 10, "H", "#FFFFFF") + '<circle cx="' + t.f2(rest[0]) + '" cy="' + t.f2(rest[1]) + '" r="10" style="fill:none;stroke:' + ink(SHAKE) + ';stroke-width:1.6;stroke-dasharray:3 2"/>';
      });
      out += ball(ox, oy, 14, "O", "#E58A8A");
      out += text("num", ox, 128, vi ? "lúc thả ra," : "at the start,") + text("num", ox, 143, vi ? "vẽ lớn gấp 2,5 lần" : "2.5 times too far");
      [[vi ? "liên kết trái" : "left bond", 0, 48], [vi ? "liên kết phải" : "right bond", 1, 122], [vi ? "góc" : "angle", 2, 196]].forEach(function (w) {
        var d = "", x, k, y;
        for (i = 0; i <= 1020; i++) {
          x = 0;
          for (k = 0; k < 3; k++) x += WAY[w[1]][k] * q[k] * Math.cos(BEAT * PLACE[k] * SPAN * i / 1020);
          y = w[2] - x * (w[1] === 2 ? 1.2 : 2);
          d += (i ? "L" : "M") + t.f2(196 + 250 * i / 1020) + " " + t.f2(y);
        }
        out += '<path class="axis" d="M196 ' + w[2] + 'H446" style="fill:none;stroke-opacity:0.4"/><path d="' + d + '" style="fill:none;stroke:' + ink(w[1] === 2 ? TURN : SHAKE) + ';stroke-width:1.3"/>' + text("lab", 446, w[2] - 25, w[0], "end");
      });
      out += '<path class="axis" d="M196 226H446" style="fill:none"/>';
      [0, 100, 200, 300].forEach(function (f) { var x = 196 + 250 * f / SPAN; out += '<line class="axis" x1="' + t.f2(x) + '" x2="' + t.f2(x) + '" y1="226" y2="230"/>' + text("num", x, 242, f + (f === 300 ? " fs" : "")); });
      [[vi ? "cùng nhịp, 3657" : "in step, 3657", m.step], [vi ? "ngược nhau, 3756" : "against each other, 3756", m.against], [vi ? "gập, 1595" : "bend, 1595", m.bend]].forEach(function (w, k) {
        var y = 254 + 24 * k;
        out += text("lab", 188, y + 13, w[0], "end") + '<rect x="196" y="' + y + '" width="250" height="16" style="fill:none;stroke:' + ink(GREY) + ';stroke-width:0.8"/><rect x="196" y="' + y + '" width="' + t.f2(2.5 * w[1]) + '" height="16" style="fill:' + ink(GREY) + ';fill-opacity:0.75"/>';
      });
      return out;
    }
  };
})());

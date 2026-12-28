/* M3, chapter 10: two strips of 100 by 0.5 mm that are tied along their length, straight at 20 degrees (eq:xpn-strip). The bow is drawn as large as it is,
   the thickness too large. The still twin is m3-10-double-strip in figs/M3/m3-10-grow.py. */
chbFigure("double-strip", (function () {
  var W = 460, H = 190, MORE = 17e-6, LESS = 12e-6, THICK = 0.5, LONG = 100, S = 3.7, X0 = 52, Y0 = 76, UP = "#B45309", LOW = "#0F6868", GREY = "#6B7280";
  function mix(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function pale(hex, part) { return "fill:color-mix(in srgb, " + hex + " " + part + "%, var(--bg, #fff));" + mix("stroke", hex); }
  function f1(x) { return x.toFixed(1); }
  function bow(q) { return 3 * (MORE - LESS) * (q - 20) / (4 * THICK); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = bow(v.t);
      return { free: 1000 * (MORE - LESS) * (v.t - 20) * LONG, end: LONG * LONG * c / 2, say: v.t < 20 ? "cold" : v.t > 20 ? "warm" : "straight" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', c = bow(v.t), mid = [], k, s, a, side;
      function word(x, y, s, a) { return '<text class="lab" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
      out += '<line x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X0 + 385) + '" y2="' + Y0 + '" style="stroke-width:1.1;stroke-dasharray:5 4;' + mix("stroke", GREY) + '"/>';
      for (k = 0; k <= 40; k++) {
        s = LONG * k / 40; a = c * s;
        mid.push([X0 + S * (c === 0 ? s : Math.sin(a) / c), Y0 + S * (c === 0 ? 0 : (1 - Math.cos(a)) / c), Math.sin(a), Math.cos(a)]);
      }
      for (side = -1; side <= 1; side += 2) {
        out += '<polygon points="' + mid.map(function (q) { return f1(q[0]) + "," + f1(q[1]); }).concat(mid.slice().reverse().map(function (q) { return f1(q[0] - 6 * side * q[2]) + "," + f1(q[1] + 6 * side * q[3]); })).join(" ") + '" style="stroke-width:1;' + pale(side < 0 ? UP : LOW, 50) + '"/>';
      }
      out += '<rect x="' + (X0 - 22) + '" y="' + (Y0 - 20) + '" width="22" height="40" style="stroke-width:1;' + pale(GREY, 50) + '"/>';
      out += word(X0 + 4, 24, vi ? "dải trên: 17 phần triệu mỗi kelvin" : "upper strip: 17 millionths for each kelvin", "start");
      out += word(X0 + 4, 128, vi ? "dải dưới: 12 phần triệu mỗi kelvin" : "lower strip: 12 millionths for each kelvin", "start");
      return out + word(W / 2, H - 30, vi ? "độ cong được vẽ đúng tỉ lệ" : "the bow is drawn to scale") + word(W / 2, H - 11, vi ? "bề dày được vẽ quá lớn" : "the thickness is drawn too large");
    }
  };
})());

/* P6, chapter 14: a ball with one dot for each open state of turning, to turn; see figure.yaml. */
chbFigure("turning-pair-as-area", (function () {
  var S = chbSpace, W = 440, H = 270, WAY = "#1D4ED8", MANY = "#B45309", GREY = "#6B7280", ENERGY = "#BE123C", FACTOR = "#0F6868", SCALE = 280;
  var PLANCK = 6.62607015e-34, BOLTZMANN = 1.380649e-23, MASS = 1.008 * 2.016 / 3.024 * 1.66053906892e-27, GOLD = Math.PI * (3 - Math.sqrt(5));
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var side = PLANCK / Math.sqrt(2 * Math.PI * MASS * BOLTZMANN * v.temperature) * 1e9, n = 4 * Math.PI * v.distance * v.distance / (side * side);
      return { side: side, states: n, say: n < 10 ? "few" : n < 100 ? "some" : "many" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', n = Math.round(m.states), r = SCALE * v.distance;
      var o = { turn: v.turn, tilt: v.tilt, cx: 130, cy: 130, scale: 1 }, back = "", front = "", i, y, a, q, s = SCALE * m.side, dot = n > 200 ? 2.6 : n > 80 ? 3.4 : 4.6;
      function place(p) { q = S.view(p, v.turn, v.tilt); return [o.cx + r * q[0], o.cy - r * q[1], q[2]]; }
      function text(x, y, s, col) { return '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '"' + (col ? ' style="fill:' + col + '"' : "") + ">" + s + "</text>"; }
      for (i = 0; i < n; i++) {
        y = 1 - (2 * i + 1) / n;
        a = i * GOLD;
        q = place([Math.sqrt(1 - y * y) * Math.cos(a), y, Math.sqrt(1 - y * y) * Math.sin(a)]);
        if (q[2] > 0) front += '<circle cx="' + t.f2(q[0]) + '" cy="' + t.f2(q[1]) + '" r="' + dot + '" fill="' + FACTOR + '"/>';
        else back += '<circle cx="' + t.f2(q[0]) + '" cy="' + t.f2(q[1]) + '" r="' + t.f2(0.7 * dot) + '" fill="none" stroke="' + FACTOR + '" stroke-opacity="0.55"/>';
      }
      q = place([0.8 * Math.sin(40 * Math.PI / 180), 0.6, 0.8 * Math.cos(40 * Math.PI / 180)]);
      var pair = '<line x1="130" y1="130" x2="' + t.f2(q[0]) + '" y2="' + t.f2(q[1]) + '" stroke="' + ENERGY + '" stroke-width="2.4"/>';
      var atom = '<circle cx="' + t.f2(q[0]) + '" cy="' + t.f2(q[1]) + '" r="9" fill="' + WAY + '" stroke="currentColor"/>';
      out += '<circle cx="130" cy="130" r="' + t.f2(r) + '" fill="' + FACTOR + '" fill-opacity="0.07" stroke="' + GREY + '" stroke-width="1.6"/>' + back;
      if (q[2] < 0) out += atom + pair + '<circle cx="130" cy="130" r="11" fill="' + MANY + '" stroke="currentColor"/>' + front;
      else out += '<circle cx="130" cy="130" r="11" fill="' + MANY + '" stroke="currentColor"/>' + front + pair + atom;
      out += '<rect x="270" y="24" width="' + t.f2(s) + '" height="' + t.f2(s) + '" fill="' + FACTOR + '" fill-opacity="0.25" stroke="' + FACTOR + '" stroke-width="1.8"/>';
      out += text(282 + s, 24 + s / 2 + 4, vi ? "viên gạch" : "one tile", FACTOR);
      out += text(270, 116, (vi ? "cạnh viên gạch: " : "side of a tile: ") + t.num(m.side, 3) + " nm");
      out += text(270, 142, (vi ? "mặt cầu: " : "surface: ") + t.num(4 * Math.PI * v.distance * v.distance, 3) + " nm²");
      out += text(270, 168, (vi ? "số chấm: " : "dots: ") + n, FACTOR);
      out += text(270, 200, vi ? "H và H₂ chạm nhau" : "H and H₂ that touch", GREY);
      out += text(270, 218, "d = " + t.num(v.distance, 2) + " nm, " + v.temperature + " K", GREY);
      out += text(20, 262, vi ? "chấm kín: phía gần bạn; vòng rỗng: phía xa" : "filled: near side; open ring: far side", GREY);
      return out;
    }
  };
})());

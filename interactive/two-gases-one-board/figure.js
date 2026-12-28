/* P8, chapter 5: two gases want the same 60 seats. K is 1 per bar for the green gas and 5 per bar for the violet one with a dot; see
   figure.yaml. The still picture is figs/P8/p8-05-pictures.py (two_gases). */
chbFigure("two-gases-one-board", (function () {
  var W = 420, H = 230, A = "#15803D", B = "#7C3AED", KA = 1, KB = 5, SEATS = [], GAS = [];

  function mix(n, seed) {                                       // a fixed order of 0 .. n - 1
    var a = [], k;
    for (k = 0; k < n; k += 1) { var s = Math.sin(12.9898 * (k + 1) + seed) * 43758.5453; a.push([s - Math.floor(s), k]); }
    return a.sort(function (x, y) { return x[0] - y[0]; }).map(function (x) { return x[1]; });
  }
  SEATS = mix(60, 3.7);
  GAS = mix(20, 1.3);
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function ball(x, y, r, strong, sits) {
    return '<circle r="' + r + '" fill-opacity="' + (sits ? 0.9 : 0.35) + '" ' + ink("fill", strong ? B : A) + ' cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '"/>' +
      (strong ? '<circle r="2.4" fill="' + (sits ? "#ffffff" : "#1f2328") + '" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '"/>' : "");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = Math.pow(10, v.lp), a = KA * p * (1 - v.y / 100), b = KB * p * v.y / 100, q = 1 + a + b;
      return { p: p, weak: 100 * a / q, strong: 100 * b / q, part: 100 * b / (a + b), say: b > a ? "wins" : "loses" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, na = Math.round(0.6 * m.weak), nb = Math.round(0.6 * m.strong), ng = Math.round(v.y / 5), state = {};
      out.push('<rect class="axis" fill="none" x="10" y="30" width="140" height="150"/>');
      for (k = 0; k < 20; k += 1) out.push(ball(30 + 25 * (GAS[k] % 5) + 5 * Math.sin(5 * k), 48 + 36 * Math.floor(GAS[k] / 5) + 5 * Math.cos(3 * k), 7.5, k < ng, false));
      out.push('<rect class="axis" fill="none" x="172" y="30" width="238" height="150"/>');
      for (k = 0; k < 60; k += 1) state[SEATS[k]] = k < nb ? 2 : k < nb + na ? 1 : 0;
      for (k = 0; k < 60; k += 1) {
        var x = 172 + 23.8 * (k % 10 + 0.5), y = 30 + 25 * (Math.floor(k / 10) + 0.5);
        out.push(state[k] ? ball(x, y, 9, state[k] === 2, true) : '<circle class="grid" fill="none" r="8.5" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '"/>');
      }
      out.push(text("lab", 80, 20, vi ? "trong khí" : "in the gas"), text("lab", 291, 20, vi ? "trên các chỗ ngồi" : "on the seats"));
      out.push(text("num", 80, 200, t.num(100 - v.y, 0) + " : " + t.num(v.y, 0)), text("num", 291, 200, t.num(100 - m.part, 0) + " : " + t.num(m.part, 0)));
      out.push(text("lab", 210, 221, vi ? "tím có chấm: khí được giữ mạnh gấp năm lần" : "violet with a dot: held five times as strongly"));
      return out.join("");
    },
  };
})());

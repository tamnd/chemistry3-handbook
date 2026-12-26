/* O3, chapter 9: two valleys and two passes, with the shares and the products; see figure.yaml. */
chbFigure("two-hills-two-valleys", (function () {
  var W = 440, H = 290, A = "#4C5FA8", B = "#8A6A2B", RED = "#0F6868", RT = 8.314462618e-3 * 298.15, X0 = 40, STEP = 24, Y0 = 200, UP = 1.72;
  var AT = { pa: 0, ta: 2, a: 4, door: 5.2, b: 6.4, tb: 8.4, pb: 10.4 };
  function x(p) { return X0 + STEP * p; }
  function y(g) { return Y0 - UP * g; }
  function part(up) { return 100 / (1 + Math.exp(up / RT)); }     // the part in per cent that is up kJ/mol higher than the other
  function soft(t, marks, ink) {
    var d = "", i, k, s, p, q;
    for (i = 0; i + 1 < marks.length; i++) {
      p = marks[i];
      q = marks[i + 1];
      for (k = 0; k <= 16; k++) {
        s = k / 16;
        d += (d ? "L" : "M") + t.f2(x(p[0] + s * (q[0] - p[0]))) + " " + t.f2(y(p[1] + (q[1] - p[1]) * (1 - Math.cos(Math.PI * s)) / 2));
      }
    }
    return '<path d="' + d + '" fill="none" stroke="' + ink + '" stroke-width="2.6"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var share = part(v.valleyB - v.valleyA), made = part(v.passB - v.passA);
      var say = v.passA === v.passB ? "level" : v.valleyA === v.valleyB ? "even" : (share < 50) === (made < 50) ? "common" : "rare";
      return { share: share, made: made, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function text(px, py, s, more) { out += '<text class="lab" x="' + t.f2(px) + '" y="' + t.f2(py) + '"' + (more || "") + ">" + s + "</text>"; }
      function dotted(x1, x2, g) { out += '<line x1="' + t.f2(x(x1)) + '" x2="' + t.f2(x(x2)) + '" y1="' + t.f2(y(g)) + '" y2="' + t.f2(y(g)) + '" stroke="#6B7280" stroke-dasharray="2 3"/>'; }
      var mid = ' text-anchor="middle"', high = Math.max(v.passA, v.passB), low = Math.min(v.passA, v.passB);
      dotted(AT.ta, 6.2, v.passA);
      dotted(4.2, AT.tb, v.passB);
      out += soft(t, [[AT.pa, -14], [AT.ta, v.passA], [AT.a, v.valleyA], [AT.door, 38]], A);
      out += soft(t, [[AT.door, 38], [AT.b, v.valleyB], [AT.tb, v.passB], [AT.pb, -14]], B);
      if (high > low) out += '<line x1="' + t.f2(x(5.2)) + '" x2="' + t.f2(x(5.2)) + '" y1="' + t.f2(y(high)) + '" y2="' + t.f2(y(low)) + '" stroke="' + RED + '" stroke-width="5"/>';
      text(x(5.2), y(high) - 8, t.num(Math.abs(v.passA - v.passB), 0) + " kJ/mol", mid + ' fill="' + RED + '"');
      text(x(AT.ta), y(v.passA) - 7, t.num(v.passA, 0), mid);
      text(x(AT.tb), y(v.passB) - 7, t.num(v.passB, 0), mid);
      text(x(AT.a), y(v.valleyA) + 17, "A " + t.num(v.valleyA, 0), mid);
      text(x(AT.b), y(v.valleyB) + 17, "B " + t.num(v.valleyB, 0), mid);
      text(x(AT.pa), 240, 'P<tspan font-size="9" dy="3">A</tspan>', mid);
      text(x(AT.pb), 240, 'P<tspan font-size="9" dy="3">B</tspan>', mid);
      [[vi ? "phần chia" : "shares", m.share], [vi ? "sản phẩm" : "products", m.made]].forEach(function (row, i) {
        var bx = 345, by = 60 + 72 * i, w = 80, b = w * row[1] / 100;
        text(bx, by - 7, row[0]);
        out += '<rect x="' + bx + '" y="' + by + '" width="' + t.f2(w - b) + '" height="20" fill="' + A + '"/><rect x="' + t.f2(bx + w - b) + '" y="' + by + '" width="' + t.f2(b) + '" height="20" fill="' + B + '"/>';
        text(bx, by + 35, "B " + t.num(row[1], 1) + " %");
      });
      text(8, 278, vi ? "mô hình, 25 °C, độ cao tính bằng kJ/mol từ cùng một mốc" : "model, 25 °C, heights in kJ/mol from one zero");
      return out;
    }
  };
})());

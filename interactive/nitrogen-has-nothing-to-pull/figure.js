/* F7, chapter 9: nitrogen and hydrogen chloride, each with a bond that gets longer and shorter; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("nitrogen-has-nothing-to-pull", (function () {
  var S = chbSpace, W = 440, H = 230;

  function arrow(p, q, colour, width, t) {                      // an arrow on the page, with its head
    var a = Math.atan2(q[1] - p[1], q[0] - p[0]), L = 6 + 1.4 * width;
    function back(d) { return t.f2(q[0] - L * Math.cos(a + d)) + " " + t.f2(q[1] - L * Math.sin(a + d)); }
    return '<line x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0] - 0.6 * L * Math.cos(a)) + '" y2="' + t.f2(q[1] - 0.6 * L * Math.sin(a)) + '" stroke="' + colour + '" stroke-width="' + width + '"/>' +
      '<path fill="' + colour + '" d="M' + t.f2(q[0]) + " " + t.f2(q[1]) + "L" + back(0.45) + "L" + back(-0.45) + 'Z"/>';
  }
  function pull(x, y, dx, dy, t, look) {                        // the dipole arrow with its middle at x, y, or a ring when there is none
    if (Math.hypot(dx, dy) < 2) return '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="5" fill="#FFFFFF" stroke="#4338CA" stroke-width="2.4"/>';
    return arrow([x - dx / 2, y - dy / 2], [x + dx / 2, y + dy / 2], look || "#4338CA", 4, t);
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var bond = 100 + v.stretch, q = v.molecule === 1 ? 0 : 1;
      return { bond: bond, dip: q * bond, change: q * v.stretch, say: v.molecule === 1 ? "equal" : v.stretch === 0 ? "still" : "band" };
    },
    draw: function (v, m, t) {
      var o = { turn: 0, tilt: 0, cx: 220, cy: 85, scale: 96 }, h = 0.9 * m.bond / 100, two = v.molecule === 1 ? ["N", "N"] : ["Cl", "H"], out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      [-0.9, 0.9].forEach(function (x) { out += '<circle cx="' + t.f2(220 + 96 * x) + '" cy="85" r="39" fill="none" stroke="#94A3B8" stroke-dasharray="4 4"/>'; });
      out += S.paint(S.molecule({ atoms: [[two[0], -h, 0, 0], [two[1], h, 0, 0]], bonds: [[0, 1, v.molecule === 1 ? 3 : 1]] }, o, t.f2));
      if (v.molecule === 2) out += '<path d="M155 206V186M285 206V186" stroke="#94A3B8" stroke-dasharray="3 3"/>';
      return out + pull(220, 170, 1.3 * m.dip, 0, t);
    },
  };
})());

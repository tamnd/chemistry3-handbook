/* F7, chapter 5: a mirror line that turns, with the pictures of the arrows x and y; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("mirror-at-an-angle", (function () {
  var W = 440, H = 270, X = 135, Y = 135, R = 88, COLOUR = ["#9F1239", "#3F6212", "#475569"];

  function short(x) {                                           // a number for the square: 0.77, and a real minus
    var s = Math.abs(x) < 0.005 ? "0" : Math.abs(Math.abs(x) - 1) < 0.005 ? "1" : Math.abs(x).toFixed(2);
    return (x <= -0.005 ? "\u2212" : "") + s;
  }
  function numbers(cx, cy, m, heads, colours, w, h, t) {        // a matrix with its middle at cx, cy
    var out = [], n = m.length, x0 = cx - n * w / 2, y0 = cy - n * h / 2, e;
    m.forEach(function (row, i) {
      row.forEach(function (x, j) {
        out.push('<text class="lab" x="' + t.f2(x0 + (j + 0.5) * w) + '" y="' + t.f2(y0 + (i + 0.5) * h + 5) + '" text-anchor="middle">' + short(x) + "</text>");
      });
    });
    heads.forEach(function (word, j) {
      out.push('<text class="lab" x="' + t.f2(x0 + (j + 0.5) * w) + '" y="' + t.f2(y0 - 8) + '" text-anchor="middle" style="fill:' + colours[j] + '">' + word + "</text>");
    });
    [-1, 1].forEach(function (s) {
      e = cx + s * (n * w / 2 + 2);
      out.push('<path d="M' + t.f2(e) + " " + t.f2(y0) + "Q" + t.f2(e + s * 12) + " " + t.f2(cy) + " " + t.f2(e) + " " + t.f2(y0 + n * h) + '" fill="none" stroke="#334155" stroke-width="1.5"/>');
    });
    return out.join("");
  }
  function arrow(p, q, colour, width, dash, t) {                // an arrow on the page
    var a = Math.atan2(q[1] - p[1], q[0] - p[0]), L = 7 + 1.5 * width;
    function back(d) { return t.f2(q[0] - L * Math.cos(a + d)) + " " + t.f2(q[1] - L * Math.sin(a + d)); }
    return '<line x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0] - 5 * Math.cos(a)) + '" y2="' + t.f2(q[1] - 5 * Math.sin(a)) + '" stroke="' + colour + '" stroke-width="' + width + '"' +
      (dash ? ' stroke-dasharray="5 4"' : "") + '/><path d="M' + t.f2(q[0]) + " " + t.f2(q[1]) + "L" + back(0.42) + "L" + back(-0.42) + 'Z" fill="' + colour + '"/>';
  }
  function clean(x) { return Math.abs(x) < 1e-12 ? 0 : x; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = 2 * v.at * Math.PI / 180;
      return { c: clean(Math.cos(g)), s: clean(Math.sin(g)), say: v.at % 180 === 0 ? "flat" : v.at === 90 ? "up" : v.at % 45 === 0 ? "swap" : v.at % 60 === 0 ? "ammonia" : "other" };
    },
    draw: function (v, m, t) {
      var g = v.at * Math.PI / 180, u = [Math.cos(g), Math.sin(g)], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/><circle cx="' + X + '" cy="' + Y + '" r="' + R + '" fill="none" stroke="#94A3B8"/>'];
      function tip(x, y, k) { return [X + k * R * x, Y - k * R * y]; }
      function word(p, text, colour) { return '<text class="lab" x="' + t.f2(p[0]) + '" y="' + t.f2(p[1] + 5) + '" text-anchor="middle" style="fill:' + colour + '">' + text + "</text>"; }
      var a = tip(u[0], u[1], 1.35), b = tip(u[0], u[1], -1.35);
      out.push('<line x1="' + t.f2(a[0]) + '" y1="' + t.f2(a[1]) + '" x2="' + t.f2(b[0]) + '" y2="' + t.f2(b[1]) + '" stroke="#B45309" stroke-width="2.4" stroke-dasharray="8 5"/>');
      out.push(arrow([X, Y], tip(1, 0, 1), "#6B7280", 1.2, true, t), arrow([X, Y], tip(0, 1, 1), "#6B7280", 1.2, true, t));
      out.push(arrow([X, Y], tip(m.s, -m.c, 1), COLOUR[1], 3, false, t), arrow([X, Y], tip(m.c, m.s, 1), COLOUR[0], 3, false, t));
      out.push(word(tip(m.c, m.s, 1.17), "x\u2032", COLOUR[0]), word(tip(m.s, -m.c, 1.17), "y\u2032", COLOUR[1]));
      out.push(numbers(345, Y, [[m.c, m.s], [m.s, clean(-m.c)]], ["x", "y"], COLOUR, 56, 44, t));
      return decimals(out.join(""), t);
    },
  };
})());

/* F7, chapter 5: one mirror that stands still, and a pair of axes that you turn; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("turn-your-own-axes", (function () {
  var W = 440, H = 270, X = 135, Y = 135, R = 92, FIXED = 65, COLOUR = ["#9F1239", "#3F6212", "#475569"];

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
      var g = 2 * (FIXED - v.by) * Math.PI / 180, a = clean(Math.cos(g)), b = clean(Math.sin(g));
      return { a: a, b: b, d: clean(-a), sum: a + clean(-a), say: Math.abs(Math.abs(a) - 1) < 1e-9 ? "along" : a === 0 ? "between" : "other" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function tip(deg, k) { return [X + k * R * Math.cos(deg * Math.PI / 180), Y - k * R * Math.sin(deg * Math.PI / 180)]; }
      function word(p, text, colour) { return '<text class="lab" x="' + t.f2(p[0]) + '" y="' + t.f2(p[1] + 5) + '" text-anchor="middle" style="fill:' + colour + '">' + text + "</text>"; }
      var a = tip(FIXED, 1.3), b = tip(FIXED, -1.3);
      out.push('<line x1="' + t.f2(a[0]) + '" y1="' + t.f2(a[1]) + '" x2="' + t.f2(b[0]) + '" y2="' + t.f2(b[1]) + '" stroke="#B45309" stroke-width="2.6" stroke-dasharray="8 5"/>');
      [0, 90].forEach(function (d, j) {
        out.push(arrow([X, Y], tip(v.by + d, 1), COLOUR[j], 3, false, t), word(tip(v.by + d, 1.16), "xy"[j], COLOUR[j]));
      });
      out.push(numbers(345, Y, [[m.a, m.b], [m.b, m.d]], ["x", "y"], COLOUR, 56, 44, t));
      return decimals(out.join(""), t);
    },
  };
})());

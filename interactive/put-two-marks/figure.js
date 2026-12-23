/* S14, chapter 7: a ring of six with one mark at the top. The reader places a second and a third mark, and may give the
   double bonds fixed places. The still picture is figs/S14/s14-07-put-two-marks.py. */
chbFigure("put-two-marks", (function () {
  var W = 420, H = 280, X = W / 2, Y = H / 2, R = 88;

  function corner(k, r) { var a = Math.PI * (k - 1) / 3; return [X + r * Math.sin(a), Y - r * Math.cos(a)]; }
  function apart(a, b) { var d = Math.abs(a - b) % 6; return Math.min(d, 6 - d); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = apart(1, v.second), say, all;
      if (v.third === 0) {
        say = a === 3 ? "across" : a === 2 ? "between" : !v.fixed ? "neighbours" : v.second === 2 ? "double" : "single";
      } else if (v.third === 1 || v.third === v.second) {
        say = "taken";
      } else {
        all = [a, apart(1, v.third), apart(v.second, v.third)].sort().join("");
        say = all === "112" ? "row" : all === "222" ? "equal" : "mixed";
      }
      return { sides: a, say: say };
    },
    draw: function (v, m, t) {
      var f = t.f2, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, p, q, ring = [];
      for (k = 1; k <= 6; k++) { p = corner(k, R); ring.push(f(p[0]) + " " + f(p[1])); }
      out.push('<path class="line" d="M' + ring.join("L") + 'Z"/>');
      if (v.fixed) for (k = 1; k <= 5; k += 2) {
        p = corner(k, R - 14); q = corner(k + 1, R - 14);
        out.push('<path class="path" d="M' + f(p[0]) + " " + f(p[1]) + "L" + f(q[0]) + " " + f(q[1]) + '"/>');
      }
      for (k = 1; k <= 6; k++) {
        p = corner(k, R); q = corner(k, R + 27);
        if (k === 1 || k === v.second || k === v.third) out.push('<circle class="dot" cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="13"/>');
        out.push('<text class="lab" x="' + f(q[0]) + '" y="' + f(q[1] + 4) + '" text-anchor="middle">' + k + "</text>");
      }
      return out.join("");
    },
  };
})());

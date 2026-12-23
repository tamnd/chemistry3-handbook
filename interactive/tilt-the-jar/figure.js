/* S1, chapter 9: two closed jars, one with water and one with sand. The child tilts both to the left or to the right. The top of
   the water stays flat. The top of the sand tilts with the jar, because the slope stays smaller than the 32 degrees of a heap.
   The still picture is figs/S1/s1-09-tilt-the-jar.py. */
chbFigure("tilt-the-jar", (function () {
  var W = 420, H = 210, STEP = 8, HALF = 40, TALL = 100, FULL = 0.38;

  function angle(v) { return Math.round(v.tilt) * STEP; }

  // the part of the jar under a flat line on the page, in the frame of the jar (y up, middle of the jar at 0,0), with the area FULL
  function under(turn) {
    var t = turn * Math.PI / 180, s = Math.sin(t), k = Math.cos(t), box = [[-HALF, -TALL / 2], [HALF, -TALL / 2], [HALF, TALL / 2], [-HALF, TALL / 2]];
    function high(p) { return -p[0] * s + p[1] * k; }
    function cut(h) {
      var out = [];
      box.forEach(function (p, i) {
        var q = box[(i + 1) % 4], a = high(p) - h, b = high(q) - h;
        if (a <= 0) out.push(p);
        if (a * b < 0) out.push([p[0] + (q[0] - p[0]) * a / (a - b), p[1] + (q[1] - p[1]) * a / (a - b)]);
      });
      return out;
    }
    function area(p) {
      var sum = 0;
      p.forEach(function (a, i) { var b = p[(i + 1) % p.length]; sum += a[0] * b[1] - a[1] * b[0]; });
      return Math.abs(sum) / 2;
    }
    var low = -90, up = 90, i, mid;
    for (i = 0; i < 40; i++) {
      mid = (low + up) / 2;
      if (area(cut(mid)) < FULL * 2 * HALF * TALL) low = mid; else up = mid;
    }
    return cut(low);
  }
  function points(p) { return p.map(function (q) { return q[0].toFixed(1) + " " + (-q[1]).toFixed(1); }).join("L"); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = angle(v);
      return { water: 0, sand: Math.abs(a), flat: a ? 1 : 2, say: a < 0 ? "left" : a > 0 ? "right" : "start" };
    },
    draw: function (v) {
      var a = angle(v), out = [];
      function path(d, fill, line, width) {
        out.push('<path d="' + d + '" fill="' + fill + '" stroke="' + line + '" stroke-width="' + width + '" stroke-linejoin="round" stroke-linecap="round"/>');
      }
      function jar(x, what) {
        // a turn to the right is clockwise on the page
        out.push('<g transform="translate(' + x + ' 110) rotate(' + a + ')">');
        var flat = FULL * TALL - TALL / 2, wet = what === "water";
        var part = wet ? under(a) : [[-HALF, -TALL / 2], [HALF, -TALL / 2], [HALF, flat], [-HALF, flat]];
        path("M-40 -50H40V50H-40Z", "#F3F9FD", "none", 0);
        path("M" + points(part) + "Z", wet ? "#A9DBF2" : "#E8CB91", "none", 0);
        if (wet) {
          var top = part.filter(function (p) { return p[1] > -TALL / 2 + 0.01; });
          path("M" + points(top), "none", "#4A9CC7", 2.6);
        } else {
          for (var i = 0; i < 60; i++) {
            var u = -36 + 72 * ((i * 0.75488) % 1), w = 47 - 30 * ((i * 0.56984) % 1);
            out.push('<circle cx="' + u.toFixed(1) + '" cy="' + w.toFixed(1) + '" r="1.3" fill="#A87B32"/>');
          }
          path("M-40 " + -flat + "H40", "none", "#8A6321", 2.6);
        }
        path("M-41 -52V42Q-41 51 -32 51H32Q41 51 41 42V-52", "none", "#5A7D93", 3);
        path("M-30 -36V22", "none", "#FFFFFF", 4);
        path("M-49 -70H49V-52H-49Z", "#3E78B8", "#1F4070", 2.4);
        path("M-11 -74H11V-40H-11Z", "#F6E7A8", "#A08A3A", 1.2);
        out.push("</g>");
      }
      out.push('<rect x="1" y="1" width="' + (W - 2) + '" height="' + (H - 2) + '" rx="12" fill="#FFF6E3" stroke="#C9B99C"/>');
      jar(115, "water");
      jar(305, "sand");
      return out.join("");
    },
  };
})());

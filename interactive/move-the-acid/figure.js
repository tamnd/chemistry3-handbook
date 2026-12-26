/* O3, chapter 12: the map of a proton and a bond, and an acid that gets stronger; see figure.yaml. */
chbFigure("move-the-acid", (function () {
  var W = 440, H = 262, A = 60, B = 75, X = 150, Y = 222, E = 196, ORANGE = "#B45309", GREEN = "#0F6868";
  function px(x) { return X + E * x; }
  function py(y) { return Y - E * y; }
  function pass(pull) {
    var s = -pull / (4 * A), u = pull / (4 * B), x = (1 + s + u) / 2, y = (1 + s - u) / 2;
    return { s: s, u: u, x: x, y: y, h: A - A * s * s + B * u * u - pull * x };
  }

  // the lines of equal height are the branches of a hyperbola round the pass
  function contours(q, t) {
    var out = [];
    for (var e = -90; e < 150; e += 10) {
      var g = q.h - e;
      [-1, 1].forEach(function (sign) {
        var run = [];
        for (var k = 0; k <= 160; k++) {
          var w = -3.2 + 0.04 * k, s, u, inside;
          if (g >= 0) {
            s = q.s + sign * Math.sqrt(g / A) * Math.cosh(w);
            u = q.u + Math.sqrt(g / B) * Math.sinh(w);
          } else {
            s = q.s + Math.sqrt(-g / A) * Math.sinh(w);
            u = q.u + sign * Math.sqrt(-g / B) * Math.cosh(w);
          }
          var x = (1 + s + u) / 2, y = (1 + s - u) / 2;
          inside = x >= 0 && x <= 1 && y >= 0 && y <= 1;
          if (inside) run.push(t.f2(px(x)) + " " + t.f2(py(y)));
          if ((!inside || k === 160) && run.length) {
            if (run.length > 1) out.push('<path class="muted" d="M' + run.join("L") + '"/>');
            run = [];
          }
        }
      });
    }
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = pass(v.pull);
      return { proton: q.x, bond: q.y, pass: q.h, say: v.pull > 0 ? "strong" : v.pull < 0 ? "weak" : "middle" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", q = pass(v.pull), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], road = [];
      function text(cls, x, y, s, anchor, colour) {
        out.push('<text class="' + cls + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + anchor + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>");
      }
      out.push(contours(q, t));
      out.push('<rect class="box" x="' + X + '" y="' + (Y - E) + '" width="' + E + '" height="' + E + '"/>');
      for (var k = 0; k <= 40; k++) {
        var a = k / 40, b = 2 * a * (1 - a);
        road.push(t.f2(px(b * (2 * q.x - 0.5) + a * a)) + " " + t.f2(py(b * (2 * q.y - 0.5) + a * a)));
      }
      out.push('<path d="M' + road.join("L") + '" fill="none" stroke="' + GREEN + '" stroke-width="2.4"/>');
      out.push('<path d="M' + t.f2(px(q.x)) + " " + Y + "V" + t.f2(py(q.y)) + "H" + X + '" fill="none" stroke="' + ORANGE + '" stroke-width="1.2" stroke-dasharray="4 3"/>');
      out.push('<circle cx="' + t.f2(px(q.x)) + '" cy="' + t.f2(py(q.y)) + '" r="5.5" fill="#fff" stroke="' + ORANGE + '" stroke-width="2"/>');
      text("num", px(q.x), Y + 13, t.num(q.x, 2), "middle", ORANGE);
      text("num", X - 5, py(q.y) + 3.5, t.num(q.y, 2), "end", ORANGE);
      text("num", X + E / 2, Y + 30, vi ? "sang phải: proton chuyển sang" : "to the right: the proton goes over", "middle");
      text("num", 6, 112, vi ? "đi lên:" : "up:", "start");
      text("num", 6, 126, vi ? "liên kết đứt" : "the bond breaks", "start");
      text("num", X - 6, Y + 12, vi ? "đầu" : "start", "end", GREEN);
      text("num", X + E + 6, Y - E + 4, vi ? "cuối" : "end", "start", GREEN);
      text("num", X + E + 6, Y - 2, vi ? "acid kéo" : "the acid pulls", "start");
      text("num", X + E + 6, Y + 11, vi ? "phía này" : "this side", "start");
      text("num", W - 6, 14, vi ? "mô hình" : "model", "end");
      return out.join("");
    },
  };
})());

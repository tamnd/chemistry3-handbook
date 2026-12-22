/* P1, chapters 13 and 14: argon atoms that push when they touch and pull when they are near, and what the two do to the pressure.
   The game and the exact line of the pairs come from the Go model sims/P1/sticky-balls in the bundle of P1. The colours are those
   of the chapter (figs/P1/_p1_13.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("sticky-balls", (function () {
  var W = 420, H = 262, ATOM = "#1D4ED8", PUSH = "#B45309", MARK = "#0F6868";
  var SCALE = 0.0315, BALL = 340, NEAR = 450, B0 = 8, B1 = 24;            /* px in 1 pm, and the size of an atom in pm */
  var X0 = 240, X1 = 408, Y0 = 158, Y1 = 28, COLD = 200, HOT = 800, LOW = 0.4, HIGH = 1.2, PLACES = 61;

  function need(x, what) {
    if (x === null) throw new Error("the bundle P1 refuses " + what);
    return x;
  }
  function mix(hex, part) { return "color-mix(in srgb, " + hex + " " + part + "%, var(--ink, #1a1a1a))"; }
  function pale(hex, part) { return "color-mix(in srgb, " + hex + " " + part + "%, var(--paper, #ffffff))"; }
  function X(k) { return X0 + (X1 - X0) * (k - COLD) / (HOT - COLD); }
  function Y(z) { return Y0 - (Y0 - Y1) * (z - LOW) / (HIGH - LOW); }
  function line(cls, x1, y1, x2, y2, style) {
    return '<line class="' + cls + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function text(cls, x, y, s, anchor, style) {
    return '<text class="' + cls + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' +
      (style ? ' style="' + style + '"' : "") + ">" + s + "</text>";
  }
  function box(v) { return need(chbSim.stickyBalls.box(v.kelvin, v.room, v.seed), "the box"); }
  /* RT for a room of 1 L, in bar */
  function law(v) { return 0.0831446261815324 * v.kelvin / v.room; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = box(v), z = 1 + b[0] - b[1];
      return { law: law(v), bar: law(v) * z, z: z, push: b[0], pull: b[1], say: z < 0.985 ? "pull" : z > 1.015 ? "push" : "even" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var b = box(v), side = b[2], n = (b.length - 3) / 3, edge = side * SCALE, atoms = [], i, j, k, d, rr, near, pts = [], z;

      /* the front half of the box; an atom with a near neighbour, in front or behind, has another colour */
      for (i = 0; i < n; i++) {
        near = false;
        for (j = 0; j < n && !near; j++) {
          if (j === i) continue;
          for (k = 0, rr = 0; k < 3; k++) {
            d = Math.abs(b[3 + 3 * i + k] - b[3 + 3 * j + k]);
            d = Math.min(d, side - d);
            rr += d * d;
          }
          near = rr < NEAR * NEAR;
        }
        if (b[5 + 3 * i] < side / 2) atoms.push([b[3 + 3 * i], b[4 + 3 * i], b[5 + 3 * i], near]);
      }
      atoms.sort(function (p, q) { return q[2] - p[2]; });
      var left = B0 + (180 - edge) / 2, top = B1 + (180 - edge) / 2;
      atoms.forEach(function (a) {
        var c = a[3] ? PUSH : ATOM, front = 1 - 2 * a[2] / side;
        out.push('<circle cx="' + t.f2(left + a[0] * SCALE) + '" cy="' + t.f2(top + a[1] * SCALE) + '" r="' + t.f2(BALL * SCALE / 2) +
          '" style="fill:' + pale(c, 25 + 50 * front) + ";stroke:" + mix(c, 80) + ';stroke-width:0.8"/>');
      });
      out.push('<rect x="' + t.f2(left) + '" y="' + t.f2(top) + '" width="' + t.f2(edge) + '" height="' + t.f2(edge) + '" style="fill:none;stroke:var(--ink, #1a1a1a);stroke-width:1.2"/>');
      out.push(text("num", B0, 14, vi ? "nửa trước của hộp" : "the front half of the box", "start"));
      out.push('<circle cx="' + (B0 + 6) + '" cy="224" r="5" style="fill:' + pale(PUSH, 60) + ";stroke:" + mix(PUSH, 80) + ';stroke-width:0.8"/>');
      out.push(text("num", B0 + 16, 227.5, vi ? "có nguyên tử khác" : "another atom is", "start"));
      out.push(text("num", B0 + 16, 241, vi ? "cách dưới " + NEAR + " pm" : "closer than " + NEAR + " pm", "start"));

      /* pV/RT against the temperature */
      out.push(line("axis", X0, Y0, X1, Y0), line("axis", X0, Y0, X0, Y1 - 6));
      [0.4, 0.6, 0.8, 1, 1.2].forEach(function (q) { out.push(line("tick", X0 - 4, Y(q), X0, Y(q)), text("num", X0 - 7, Y(q) + 3.5, t.num(q, 1), "end")); });
      [200, 400, 600, 800].forEach(function (q) { out.push(line("tick", X(q), Y0, X(q), Y0 + 4), text("num", X(q), Y0 + 15, q)); });
      out.push(text("num", (X0 + X1) / 2, Y0 + 28, vi ? "nhiệt độ (K)" : "temperature (K)"));
      out.push('<text class="num" x="' + (X0 - 22) + '" y="14"><tspan font-style="italic">pV</tspan>/<tspan font-style="italic">RT</tspan></text>');
      out.push(line("axis", X0, Y(1), X1, Y(1), "stroke-dasharray:1.5 3"));
      out.push(text("num", X1, Y(1) + 13, vi ? "định luật" : "the law", "end"));
      z = need(chbSim.stickyBalls.pairs(v.room, COLD, HOT, PLACES), "the pairs");
      for (i = 0; i < PLACES; i++) if (z[i] >= LOW) pts.push(t.f2(X(COLD + (HOT - COLD) * i / (PLACES - 1))) + "," + t.f2(Y(z[i])));
      out.push('<polyline points="' + pts.join(" ") + '" fill="none" stroke-width="1.6" stroke-dasharray="5 3" style="stroke:' + mix(MARK, 80) + '"/>');
      out.push(text("num", X1, Y(0.6), vi ? "nét đứt: chỉ tính" : "dashed: pairs of", "end"));
      out.push(text("num", X1, Y(0.6) + 13, vi ? "từng cặp nguyên tử" : "atoms alone", "end"));
      out.push('<circle cx="' + t.f2(X(v.kelvin)) + '" cy="' + t.f2(Y(Math.max(LOW, Math.min(HIGH + 0.03, m.z)))) + '" r="4.2" style="fill:' + mix(MARK, 80) + '"/>');

      /* the two parts, one below the other on one scale */
      var one = 118 / Math.max(1.2, m.push, m.pull), at = X0 + 6;
      [[m.push, PUSH, vi ? "đẩy" : "pushes", "+", 208], [m.pull, ATOM, vi ? "hút" : "pulls", "−", 230]].forEach(function (r) {
        out.push('<rect x="' + at + '" y="' + (r[4] - 7) + '" width="' + t.f2(r[0] * one) + '" height="13" style="fill:' + mix(r[1], 80) + ';fill-opacity:0.75"/>');
        out.push(text("num", at - 5, r[4] + 3.5, r[2], "end"));
        out.push(text("num", at + r[0] * one + 5, r[4] + 3.5, r[3] + t.num(r[0], 2), "start"));
      });
      out.push(text("num", at, 252, vi ? "phần thêm vào và bớt đi của số 1" : "added to the 1 of the law, and taken away", "middle"));
      return out.join("");
    },
  };
})());

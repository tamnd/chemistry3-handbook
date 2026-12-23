/* P2, chapter 6: a line through two points of the curve and the tangent between them. The curve is the fit of run 26 of
   Daniels and Johnston (1921), and the dots are the points of their table; see figure.yaml. The colours are those of the chapter
   (figs/P2/_p2_06.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("tangent-on-curve", (function () {
  var W = 400, H = 226, GAS = "#4C7391";
  var P0 = 335.34594973652946, K = 0.09002401104994329;       // mmHg, 1/min
  var READ = [[3, 258.4], [4, 236.3], [5, 215.4], [6, 196.1], [7, 179.4], [8, 163.3], [9, 148.5], [10, 135.6], [12, 113.5],
    [14, 94.9], [16, 79.1], [18, 65.4], [22, 45.6], [26, 32], [30, 22.3]];   // min, mmHg: the points up to 30 min
  var X0 = 40, X1 = 372, Y0 = 188, Y1 = 22, END = 30, TOP = 350;

  function p(t) { return P0 * Math.exp(-K * t); }
  function X(t) { return X0 + (X1 - X0) * t / END; }
  function Y(q) { return Y0 - (Y0 - Y1) * q / TOP; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function seg(c, a, b, d, e) {
    return '<line class="' + c + '" x1="' + X(a).toFixed(2) + '" y1="' + Y(b).toFixed(2) + '" x2="' + X(d).toFixed(2) + '" y2="' + Y(e).toFixed(2) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.t - v.w / 2, b = v.t + v.w / 2, chord = (p(b) - p(a)) / v.w, tangent = -K * p(v.t);
      return { t: v.t, w: v.w, chord: chord, tangent: tangent, off: 100 * (chord / tangent - 1),
        say: v.w === 1 ? "touch" : v.w <= 4 ? "near" : "wide" };
    },
    draw: function (v, m, t) {
      var out = [], a = v.t - v.w / 2, b = v.t + v.w / 2, pts = [], i, half, q;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 100, 200, 300].forEach(function (y) {
        if (y) out.push(seg("grid", 0, y, END, y));
        out.push(text("num", X0 - 6, Y(y) + 3.5, y, "end"));
      });
      [0, 5, 10, 15, 20, 25, 30].forEach(function (x) {
        if (x) out.push(seg("grid", x, 0, x, TOP));
        out.push(text("num", X(x), Y0 + 14, x));
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push(text("lab", X1 + 8, Y0 + 30, '<tspan class="it">t</tspan> (min)', "end"));
      out.push(text("lab", X0 + 6, Y1 - 5, '<tspan class="it">p</tspan> (mmHg)', "start"));

      for (i = 0; i <= 120; i++) pts.push(t.f2(X(i / 4)) + "," + t.f2(Y(p(i / 4))));
      out.push('<polyline fill="none" stroke-width="1.6" ' + ink("stroke", GAS) + ' points="' + pts.join(" ") + '"/>');
      READ.forEach(function (r) {
        out.push('<circle r="2" ' + ink("fill", GAS) + ' cx="' + t.f2(X(r[0])) + '" cy="' + t.f2(Y(r[1])) + '"/>');
      });

      // the fall and the time between the two points
      out.push(seg("ref", a, p(a), a, p(b)) + seg("ref", a, p(b), b, p(b)));
      // the tangent, dashed, and the line through the two points, a little longer than the points
      half = 7;
      q = p(v.t);
      out.push(seg("alt", v.t - Math.min(half, v.t), q - Math.min(half, v.t) * m.tangent, v.t + half, q + half * m.tangent));
      half = Math.max(7, v.w / 2 + 1.5);
      var mid = (p(a) + p(b)) / 2, right = Math.min(half, -mid / m.chord), left = Math.min(half, v.t, (TOP - mid) / -m.chord);
      out.push(seg("path", v.t - left, mid - left * m.chord, v.t + right, mid + right * m.chord));
      out.push('<circle class="dot-a" r="3.6" cx="' + t.f2(X(a)) + '" cy="' + t.f2(Y(p(a))) + '"/>');
      out.push('<circle class="dot-a" r="3.6" cx="' + t.f2(X(b)) + '" cy="' + t.f2(Y(p(b))) + '"/>');
      if (v.w > 2) {
        if (Y(p(b)) < Y0 - 16) out.push(text("lab", X(v.t), Y(p(b)) + 12, t.num(v.w, 0) + " min"));
        out.push(text("lab", X(a) + (a < 3 ? 5 : -5), (Y(p(a)) + Y(p(b))) / 2 + 4, "\u2212" + t.num(p(a) - p(b), 0), a < 3 ? "start" : "end"));
      }
      var vi = t.lang === "vi";
      out.push('<line class="path" x1="236" y1="34" x2="256" y2="34"/>' + text("lab", 262, 38, vi ? "đường qua hai điểm" : "line through two points", "start"));
      out.push('<line class="alt" x1="236" y1="50" x2="256" y2="50"/>' + text("lab", 262, 54, vi ? "tiếp tuyến" : "tangent", "start"));
      return out.join("");
    },
  };
})());

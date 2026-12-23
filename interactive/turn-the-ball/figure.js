/* Q1, chapter 4: the function P(cos theta) cos(M phi) on a ball, blue above zero and orange below, as strong as its height. z is the axis of the ball and goes up, x is
   phi = 0. The signs and the first view are those of figs/Q1/_q1_04.py. */
chbFigure("turn-the-ball", (function () {
  var S = chbSpace, W = 420, H = 270, R = 104, STEP = 6, RAD = Math.PI / 180, BLUE = [29, 78, 216], RUST = [180, 83, 9];

  function leg(j, m, c) {                         // the associated function of Legendre, without the extra sign
    var s = Math.sqrt(Math.max(0, 1 - c * c)), low = 0, now = 1, k, next;
    for (k = 1; k <= m; k++) now *= (2 * k - 1) * s;
    for (k = m; k < j; k++) { next = ((2 * k + 1) * c * now - (k + m) * low) / (k - m + 1); low = now; now = next; }
    return now;
  }
  function zeros(j, m) {                          // the angles from the pole where it is zero, the poles left out
    var out = [], k, a, b, c;
    for (k = 1; k < 179; k++) {
      a = k + 0.31; b = a + 1;
      if (leg(j, m, Math.cos(a * RAD)) * leg(j, m, Math.cos(b * RAD)) >= 0 || b > 179.5) continue;
      while (b - a > 1e-9) { c = (a + b) / 2; if (leg(j, m, Math.cos(a * RAD)) * leg(j, m, Math.cos(c * RAD)) > 0) a = c; else b = c; }
      out.push(a);
    }
    return out;
  }
  function point(theta, phi) {                    // z of the ball is up on the page, x of the ball is toward the reader before the turn
    var s = Math.sin(theta * RAD);
    return [s * Math.sin(phi * RAD), Math.cos(theta * RAD), s * Math.cos(phi * RAD)];
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var m = Math.min(v.m, v.j), rings = zeros(v.j, m).length;
      return { poles: m, rings: rings, all: m + rings, say: v.m > v.j ? "over" : v.j === 0 ? "still" : m === 0 ? "belts" : m === v.j ? "strips" : "patches" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: R }, M = m.poles, big = 0, out = [], a, b, k, near, far;
      function edge(p) {                          // a corner behind the edge of the ball is pulled to the edge
        var q = S.view(p, v.turn, v.tilt), n = q[2] < 0 ? Math.hypot(q[0], q[1]) || 1 : 1;
        return t.f2(o.cx + R * q[0] / n) + " " + t.f2(o.cy - R * q[1] / n);
      }
      function axis(sign) {
        var p = S.place([0, sign, 0], o, true), q = S.place([0, 1.22 * sign, 0], o, true);
        return '<path class="line" d="M' + t.f2(p.x) + " " + t.f2(p.y) + "L" + t.f2(q.x) + " " + t.f2(q.y) + '"/>' +
          (sign > 0 ? '<text class="lab it" x="' + t.f2(q.x + 7) + '" y="' + t.f2(q.y + 5) + '">z</text>' : "");
      }
      function curve(f, n) {                      // the near part of a line on the ball
        var d = "", pen = "M", i, q;
        for (i = 0; i <= n; i++) {
          q = S.view(f(i / n), v.turn, v.tilt);
          if (q[2] < 0) { pen = "M"; continue; }
          d += pen + t.f2(o.cx + R * q[0]) + " " + t.f2(o.cy - R * q[1]);
          pen = "L";
        }
        return d ? '<path fill="none" stroke="#1F2328" stroke-width="1" d="' + d + '"/>' : "";
      }
      near = S.view([0, 1, 0], v.turn, v.tilt)[2] >= 0 ? 1 : -1; far = -near;
      for (k = 0; k <= 180; k++) big = Math.max(big, Math.abs(leg(v.j, M, Math.cos(k * RAD))));
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', axis(far), '<circle class="atom" cx="' + o.cx + '" cy="' + o.cy + '" r="' + R + '" fill="#FFFFFF"/>');
      for (a = 0; a < 180; a += STEP) {
        for (b = 0; b < 360; b += STEP) {
          if (S.view(point(a + STEP / 2, b + STEP / 2), v.turn, v.tilt)[2] < -0.08) continue;
          var h = leg(v.j, M, Math.cos((a + STEP / 2) * RAD)) * Math.cos(M * (b + STEP / 2) * RAD) / big, c = h > 0 ? BLUE : RUST, w = 0.85 * Math.abs(h);
          c = "rgb(" + c.map(function (x) { return Math.round(255 + w * (x - 255)); }).join(",") + ")";
          out.push('<path fill="' + c + '" stroke="' + c + '" stroke-width="0.6" d="M' + [[a, b], [a + STEP, b], [a + STEP, b + STEP], [a, b + STEP]].map(function (e) { return edge(point(e[0], e[1])); }).join("L") + 'Z"/>');
        }
      }
      zeros(v.j, M).forEach(function (theta) { out.push(curve(function (s) { return point(theta, 360 * s); }, 120)); });
      for (k = 0; k < 2 * M; k++) out.push(curve(function (s) { return point(180 * s, (90 + 180 * k) / M); }, 60));
      out.push('<circle fill="none" stroke="#1F2328" cx="' + o.cx + '" cy="' + o.cy + '" r="' + R + '"/>', axis(near));
      out.push('<text class="lab" x="14" y="24"><tspan font-style="italic">J</tspan> = ' + v.j + '</text><text class="lab" x="14" y="42"><tspan font-style="italic">M</tspan> = ' + M + "</text>");
      return out.join("");
    },
  };
})());

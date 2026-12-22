/* P2, chapter 8: the charge runs along a chain of five water molecules, and no proton goes further than to the next
   molecule. The same chain as in figs/P2/p2-08-proton-relay.py. Lengths in angstroms. */
chbFigure("proton-relay", (function () {
  var W = 420, H = 150, OO = 2.8, OH = 1.0, LEAN = 10 * Math.PI / 180, N = 5, MARKED = 1, S = 29, X0 = 48, Y0 = 72;
  var RAD = Math.PI / 180;

  function oxygen(i) { return [i * OO * Math.cos(LEAN), (i % 2 ? 0.5 : -0.5) * OO * Math.sin(LEAN)]; }
  function done(t, i) { return Math.min(1, Math.max(0, t - i)); }
  function bridge(i, u) {
    var p = oxygen(i), q = oxygen(i + 1), s = (OH + u * (OO - 2 * OH)) / OO;
    return [p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])];
  }
  function turned(p, a) { return [p[0] + OH * Math.cos(a * RAD), p[1] + OH * Math.sin(a * RAD)]; }
  function far(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1]); }

  // The place of the charge: at an O atom after a whole step, and between two of them on the way.
  function charge(t) {
    var i = Math.min(N - 2, Math.floor(t + 1e-9)), p = oxygen(i), q = oxygen(i + 1), u = t - i;
    return [p[0] + u * (q[0] - p[0]), p[1] + u * (q[1] - p[1])];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var whole = Math.abs(v.step - Math.round(v.step)) < 1e-9;
      return { charge: far(charge(0), charge(v.step)), proton: far(bridge(MARKED, 0), bridge(MARKED, done(v.step, MARKED))),
        say: v.step < 1e-9 ? "start" : v.step > 4 - 1e-9 ? "end" : whole ? "held" : "way" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      function X(p) { return t.f2(X0 + S * p[0]); }
      function Y(p) { return t.f2(Y0 - S * p[1]); }
      function line(c, p, q) {
        return '<line class="' + c + '" x1="' + X(p) + '" y1="' + Y(p) + '" x2="' + X(q) + '" y2="' + Y(q) + '"/>';
      }
      function ball(p, r, fill) {
        return '<circle class="atom" cx="' + X(p) + '" cy="' + Y(p) + '" r="' + r + '" fill="' + fill + '"/>';
      }
      var at = charge(v.step), balls = [], sign;
      out.push('<circle class="fill-soft" cx="' + X(at) + '" cy="' + Y(at) + '" r="' + 1.42 * S + '"/>');
      for (i = 0; i < N - 1; i++) {
        var u = done(v.step, i), h = bridge(i, u), p = oxygen(i), q = oxygen(i + 1);
        out.push(line("ref", p, q));
        if (u < 0.35) out.push(line("stick", p, h));
        if (u > 0.65) out.push(line("stick", q, h));
        balls.push(i === MARKED ? '<circle class="atom fill-a" cx="' + X(h) + '" cy="' + Y(h) + '" r="8.5"/>' : ball(h, 8.5, "#ffffff"));
      }
      for (i = 0; i < N; i++) {
        var o = oxygen(i), left = i ? done(v.step, i - 1) : 1 - 0.5 * Math.min(1, v.step);
        var side = turned(o, (i % 2 ? 1 : -1) * (105 - 30 * left)), ends = [side];
        if (i === 0) ends.push(turned(o, 172));
        if (i === N - 1) ends.push(turned(o, 8));
        ends.forEach(function (e) { out.push(line("stick", o, e)); balls.push(ball(e, 8.5, "#ffffff")); });
        balls.push(ball(o, 12.2, "#C30503"), '<text class="symbol" x="' + X(o) + '" y="' + t.f2(Y0 - S * o[1] + 4.6) +
          '" font-size="13" fill="#ffffff" text-anchor="middle">O</text>');
      }
      sign = '<text class="lab" x="' + t.f2(X0 + S * at[0]) + '" y="' + t.f2(Y0 - S * at[1] - 1.42 * S - 4) +
        '" font-size="16" text-anchor="middle">+</text>';
      return out.join("") + balls.join("") + sign;
    },
  };
})());

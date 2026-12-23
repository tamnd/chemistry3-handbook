/* Q1, chapter 5: the share of the electron inside a ball that grows, for 1s, 2s and 2p of hydrogen; see figure.yaml. The dots are drawn by chbSpace.cloud with a fixed seed, and the share comes from the formula. */
chbFigure("ball-that-holds-ninety", (function () {
  var S = chbSpace, W = 460, H = 250, A0 = 52.9177210544, DOTS = 600, RMAX = 800, made = {};
  var STATE = [{ n: 1, l: 0, name: "1s", colour: "#6D28D9" }, { n: 2, l: 0, name: "2s", colour: "#1D4ED8" }, { n: 2, l: 1, name: "2p", colour: "#B45309" }];

  function inside(state, x) {                                   // x is the radius in bohr
    if (state === 1) return 1 - Math.exp(-2 * x) * (1 + 2 * x + 2 * x * x);
    if (state === 2) return 1 - Math.exp(-x) * (1 + x + x * x / 2 + Math.pow(x, 4) / 8);
    return 1 - Math.exp(-x) * (1 + x + x * x / 2 + Math.pow(x, 3) / 6 + Math.pow(x, 4) / 24);
  }
  function dots(k) {
    if (!made[k]) made[k] = S.cloud(STATE[k].n, STATE[k].l, 0, DOTS, 5150 + 1000 * k);
    return made[k];
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = inside(v.state, v.radius / A0), lo = 0, hi = 40, mid;
      while (hi - lo > 1e-13) { mid = (lo + hi) / 2; if (inside(v.state, mid) < 0.9) lo = mid; else hi = mid; }
      return { share: 100 * p, left: 100 * (1 - p), say: Math.abs(v.radius - lo * A0) <= 2.5 ? "ninety" : p < 0.9 ? "less" : "more" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = STATE[v.state - 1], cx = 108, cy = 120, K = 100 / RMAX, X = 250, Y = 206, PX = 190 / RMAX, PY = 1.7, out, i, pts = "", in_ = "", far = "";
      out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      dots(v.state - 1).forEach(function (d) {                  // z goes up and y goes to the right
        var x = cx + d[1] * A0 * K, y = cy - d[2] * A0 * K, here = Math.hypot(d[0], d[1], d[2]) * A0 <= v.radius;
        if (Math.hypot(x - cx, y - cy) > 107) return;
        var one = "M" + t.f2(x) + " " + t.f2(y) + "h0";
        if (here) in_ += one; else far += one;
      });
      out += '<path fill="none" stroke-linecap="round" stroke-width="2" stroke-opacity="0.75" ' + ink("stroke", "#94A3B8") + ' d="' + (far || "M0 0") + '"/><path fill="none" stroke-linecap="round" stroke-width="2.2" ' + ink("stroke", s.colour) + ' d="' + (in_ || "M0 0") + '"/>';
      out += '<circle class="line" cx="' + cx + '" cy="' + cy + '" r="' + t.f2(v.radius * K) + '"/>' + text("lab", 16, 20, s.name, "start") + text("num", cx, 244, vi ? "Mô phỏng: 600 lần tìm" : "Simulated: 600 looks");
      for (i = 0; i <= 4; i++) out += '<line class="grid" x1="' + X + '" x2="' + (X + 190) + '" y1="' + t.f2(Y - 25 * i * PY) + '" y2="' + t.f2(Y - 25 * i * PY) + '"/>' + (i === 4 ? text("num", X - 6, Y - 100 * PY + 1, 100, "end") : text("num", X - 6, Y - 25 * i * PY + 3.5, 25 * i, "end")) + text("num", X + 200 * i * PX, Y + 15, 200 * i);
      out += '<line class="axis" x1="' + X + '" x2="' + (X + 196) + '" y1="' + Y + '" y2="' + Y + '"/><line class="axis" x1="' + X + '" x2="' + X + '" y1="' + Y + '" y2="28"/><line class="ref" x1="' + X + '" x2="' + (X + 190) + '" y1="' + t.f2(Y - 90 * PY) + '" y2="' + t.f2(Y - 90 * PY) + '"/>';
      out += text("num", X - 6, Y - 90 * PY + 5.5, "90", "end") + text("num", X - 10, 18, vi ? "phần bên trong, %" : "share inside, %", "start") + text("num", X + 95, Y + 32, vi ? "bán kính, pm" : "radius, pm");
      for (i = 0; i <= 160; i++) pts += (i ? "L" : "M") + t.f2(X + 5 * i * PX) + " " + t.f2(Y - 100 * inside(v.state, 5 * i / A0) * PY);
      out += '<path fill="none" stroke-width="2.4" ' + ink("stroke", s.colour) + ' d="' + pts + '"/>';
      return out + '<line class="alt" x1="' + t.f2(X + v.radius * PX) + '" x2="' + t.f2(X + v.radius * PX) + '" y1="' + Y + '" y2="' + t.f2(Y - m.share * PY) + '"/><circle r="4.5" ' + ink("fill", s.colour) + ' cx="' + t.f2(X + v.radius * PX) + '" cy="' + t.f2(Y - m.share * PY) + '"/>';
    },
  };
})());

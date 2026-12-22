/* P1, chapter 12: a sigma and a pi wave on the cut halfway between the nuclei, while the molecule turns; see figure.yaml. */
chbFigure("sigma-pi-turn", (function () {
  var W = 400, H = 220, A0 = 52.917721, Z = 2.275, HALF = 60.376, MARK = 40, UP = "#B3471B", DOWN = "#0F6868";

  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 80%, var(--ink, #1a1a1a))"'; }
  function fall(y, z) { return Math.exp(-Z * Math.sqrt(HALF * HALF + y * y + z * z) / A0); }
  function sigma(y, z) { return HALF * fall(y, z); }
  function pi(y, z, a) { return (z * Math.cos(a) - y * Math.sin(a)) * fall(y, z); }
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.angle * Math.PI / 180, p = pi(0, MARK, a) / pi(0, MARK, 0);
      if (Math.abs(p) < 1e-9) { p = 0; }
      var say = v.angle < 1 ? "start" : v.angle > 179 ? "half" : p === 0 ? "node" : p > 0 ? "turning" : "minus";
      return { a: a, sigma: sigma(0, MARK) / sigma(0, MARK), pi: p, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], top = [0, 0], i, j, w, r, k;
      for (i = 0; i < 90; i += 2) { top[0] = Math.max(top[0], sigma(0, i)); top[1] = Math.max(top[1], pi(0, i, 0)); }
      [105, 295].forEach(function (cx, which) {
        var cy = 118, u = 0.8, R = 84;
        out.push('<circle fill="none" class="ref" cx="' + cx + '" cy="' + cy + '" r="' + R + '"/>');
        for (i = -9; i <= 9; i++) {
          for (j = -9; j <= 9; j++) {
            if (i * i + j * j > 81) { continue; }
            w = (which ? pi(11 * i, 11 * j, m.a) : sigma(11 * i, 11 * j)) / top[which];
            r = 4.8 * Math.sqrt(Math.abs(w));
            if (r > 0.6) { out.push('<circle ' + mix("fill", w > 0 ? DOWN : UP) + ' cx="' + t.f2(cx + u * 11 * i) + '" cy="' + t.f2(cy - u * 11 * j) + '" r="' + t.f2(r) + '"/>'); }
          }
        }
        if (which) {
          var dx = R * Math.cos(m.a), dy = R * Math.sin(m.a);
          out.push('<line stroke="currentColor" stroke-width="1.4" stroke-dasharray="5 4" x1="' + t.f2(cx - dx) + '" y1="' + t.f2(cy + dy) + '" x2="' + t.f2(cx + dx) + '" y2="' + t.f2(cy - dy) + '"/>');
        }
        k = cy - u * MARK;
        out.push('<circle fill="none" stroke="currentColor" stroke-width="2" cx="' + cx + '" cy="' + t.f2(k) + '" r="7.5"/>');
      });
      out.push(text("lab", 105, 20, "σ") + text("lab", 295, 20, "π"));
      return out.join("");
    },
  };
})());

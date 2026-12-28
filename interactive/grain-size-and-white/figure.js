/* T4, chapter 8: light turned back by round grains of one size, a model with the series of Mie. See figure.yaml. */
chbFigure("grain-size-and-white", (function () {
  var W = 440, H = 280, L = 42, R = 300, TOP = 34, FOOT = 222, HIGH = 12, BINDER = 1.5, TEAL = "#0F766E", GREY = "#64748B", kept = {}, best;

  /* One size and one wave, both in micrometres: 1.5 Q (1 - g) / size, without damping inside the ball. */
  function oneWave(n, size, light) {
    var x = Math.PI * size * BINDER / light, m = n / BINDER, last = Math.floor(x + 4 * Math.cbrt(x) + 2) + 1, y = m * x;
    var top = Math.floor(Math.max(last, y) + 16), d = [], k, p, q, p0 = Math.cos(x), p1 = Math.sin(x), c0 = -Math.sin(x), c1 = Math.cos(x), waves = [], full = 0, ahead = 0, a, b;
    d[top] = 0;
    for (k = top; k > 0; k--) d[k - 1] = k / y - 1 / (d[k] + k / y);
    function part(f) {
      var up = f * p - p1, side = -(f * q - c1), size2 = up * up + side * side;
      return [up * up / size2, -up * side / size2];
    }
    for (k = 1; k <= last; k++) {
      p = (2 * k - 1) * p1 / x - p0;
      q = (2 * k - 1) * c1 / x - c0;
      waves.push([part(d[k] / m + k / x), part(d[k] * m + k / x)]);
      p0 = p1; p1 = p; c0 = c1; c1 = q;
    }
    function dot(u, w) { return u[0] * w[0] + u[1] * w[1]; }
    for (k = 1; k <= last; k++) {
      a = waves[k - 1][0]; b = waves[k - 1][1];
      full += (2 * k + 1) * (dot(a, a) + dot(b, b));
      ahead += (2 * k + 1) / (k * (k + 1)) * dot(a, b);
      if (k < last) ahead += k * (k + 2) / (k + 1) * (dot(a, waves[k][0]) + dot(b, waves[k][1]));
    }
    return 1.5 * (2 / (x * x) * full - 4 / (x * x) * ahead) / size;
  }
  function turned(n, size) {
    var sum = 0, k;
    for (k = 0; k <= 10; k++) sum += oneWave(n, size, 0.5 + 0.01 * k);
    return sum / 11;
  }
  function curve(n) {
    var name = n.toFixed(3), k;
    if (!kept[name]) {
      kept[name] = [];
      for (k = 1; k <= 100; k++) kept[name].push(turned(n, k / 100));
    }
    return kept[name];
  }
  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function px(s) { return L + (R - L) * s; }
  function py(u) { return FOOT - (FOOT - TOP) * u / HIGH; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = turned(v.index, v.size);
      best = best || turned(2.609, 0.21);
      return {
        back: u, part: 100 * u / best, grains: 100 * Math.pow(0.21 / v.size, 3),
        say: v.index < 1.6 ? "same" : v.size < 0.1 ? "fine" : v.size > 0.45 ? "coarse" : "good",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, y, r, n, i, j, white;
      function say(text) { return vi ? text.replace(".", ",") : text; }
      function path(list) { return "M" + L + " " + FOOT + list.map(function (u, i) { return "L" + t.f2(px((i + 1) / 100)) + " " + t.f2(py(u)); }).join(""); }
      for (k = 0; k <= 12; k += 3) {
        y = t.f2(py(k));
        out.push('<line class="grid" x1="' + L + '" y1="' + y + '" x2="' + R + '" y2="' + y + '"/><text class="num" x="' + (L - 6) + '" y="' + t.f2(py(k) + 4) + '" text-anchor="end">' + k + "</text>");
      }
      for (k = 0; k <= 10; k += 2) out.push('<text class="num" x="' + t.f2(px(k / 10)) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + say(String(k / 10)) + "</text>");
      out.push('<path class="axis" fill="none" d="M' + L + " " + TOP + "V" + FOOT + "H" + R + '"/>');
      out.push('<text class="lab" x="8" y="18" text-anchor="start">' + (vi ? "ánh sáng bị hắt lại" : "light turned back") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 38) + '" text-anchor="middle">' + (vi ? "cỡ hạt, µm" : "size of the grains, µm") + "</text>");
      out.push('<path fill="none" d="' + path(curve(2.609)) + '" style="' + ink("stroke", GREY) + ';stroke-width:1;stroke-dasharray:4 3"/>');
      out.push('<path fill="none" d="' + path(curve(v.index)) + '" style="' + ink("stroke", TEAL) + ';stroke-width:2.4"/>');
      out.push('<line class="ref" x1="' + t.f2(px(v.size)) + '" y1="' + t.f2(py(m.back)) + '" x2="' + t.f2(px(v.size)) + '" y2="' + FOOT + '"/>');
      out.push('<circle class="dot-a" r="5" cx="' + t.f2(px(v.size)) + '" cy="' + t.f2(py(m.back)) + '"/>');
      out.push('<text class="num" x="' + R + '" y="' + (TOP - 8) + '" text-anchor="end">' + (vi ? "nét đứt: rutile" : "dashed: rutile") + "</text>");
      /* The film at the right, over a black card: the more light comes back, the whiter. The share is s/(1 + s) with s = 0.6 times the number of the curve. */
      white = 0.6 * m.back / (1 + 0.6 * m.back);
      out.push('<rect x="326" y="' + TOP + '" width="94" height="' + (FOOT - TOP) + '" fill="#111111"/>');
      r = Math.min(40, 100 * v.size / 2); n = Math.max(1, Math.min(9, Math.floor(94 / (3.2 * r))));
      k = 'rgba(255,255,255,' + white.toFixed(3) + ")";
      out.push('<rect x="326" y="' + (TOP + 60) + '" width="94" height="' + (FOOT - TOP - 60) + '" fill="' + k + '"/>');
      for (i = 0; i < n; i++) for (j = 0; j < 14; j++) {
        y = 94 / n * (j + 0.5);
        if (y + r < FOOT - TOP - 60) out.push('<circle cx="' + t.f2(326 + 94 / n * (i + 0.5)) + '" cy="' + t.f2(TOP + 60 + y) + '" r="' + t.f2(r) + '" fill="none" stroke="#64748B" stroke-width="0.7"/>');
      }
      out.push('<text x="373" y="' + (TOP + 34) + '" text-anchor="middle" style="fill:#ffffff;font-size:12px">' + (vi ? "nền đen" : "black card") + "</text>");
      out.push('<text class="num" x="373" y="' + (FOOT + 16) + '" text-anchor="middle">' + (vi ? "một màng trên nền" : "a film on a card") + "</text>");
      return out.join("");
    },
  };
})());

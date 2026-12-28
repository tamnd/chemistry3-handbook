/* P10, Chapter 4: the chance of each count for a mean that you choose, with the bell curve of the same mean and spread; see figure.yaml. */
chbFigure("shape-for-a-mean", (function () {
  var X0 = 48, X1 = 428, Y0 = 262, Y1 = 40, N = 54;
  function chances(m) {
    var p = [Math.exp(-m)], n;
    for (n = 1; n <= 120; n++) p.push(p[n - 1] * m / n);                    // the step of the chapter: times the mean, divided by the count
    return p;
  }
  function px(n) { return X0 + (X1 - X0) * (n + 0.8) / (N + 1.6); }
  return {
    view: "0 0 440 320",
    model: function (v) {
      var p = chances(v.mean), s = Math.sqrt(v.mean), in_ = 0, n;
      for (n = 0; n <= 120; n++) if (Math.abs(n - v.mean) <= s + 1e-9) in_ += p[n];
      return { none: 100 * p[0], spread: s, inside: 100 * in_, likely: Math.floor(v.mean), say: v.mean < 3 ? "silent" : v.mean < 10 ? "leans" : v.mean < 25 ? "nearly" : "bell" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", p = chances(v.mean), out = "", top = 0, n, x, w = (X1 - X0) / (N + 1.6) * 0.84, h, pts = [], u, step;
      for (n = 0; n <= N; n++) top = Math.max(top, 100 * p[n]);
      step = top > 40 ? 20 : top > 20 ? 10 : top > 10 ? 5 : 2;
      top = step * Math.ceil(top / step + 0.15);
      function py(q) { return Y0 - (Y0 - Y1) * q / top; }
      for (u = 0; u <= top; u += step) {
        out += '<line x1="' + X0 + '" y1="' + t.f2(py(u)) + '" x2="' + X1 + '" y2="' + t.f2(py(u)) + '" stroke="#D1D5DB" stroke-width="1"/><text class="lab" x="' + (X0 - 6) + '" y="' + t.f2(py(u) + 4) + '" text-anchor="end">' + u + "</text>";
      }
      for (n = 0; n <= N; n++) {
        h = Y0 - py(100 * p[n]);
        x = px(n);
        if (h > 0.2) out += '<rect x="' + t.f2(x - w / 2) + '" y="' + t.f2(Y0 - h) + '" width="' + t.f2(w) + '" height="' + t.f2(h) + '" fill="' + (Math.abs(n - v.mean) <= m.spread + 1e-9 ? "#4F9797" : "#BFD9D9") + '" stroke="#0F6868" stroke-width="0.7"/>';
        if (n % 10 === 0) out += '<text class="lab" x="' + t.f2(x) + '" y="' + (Y0 + 18) + '" text-anchor="middle">' + n + "</text>";
      }
      for (u = -0.8; u <= N + 0.8; u += 0.2) {
        h = 100 * Math.exp(-(u - v.mean) * (u - v.mean) / (2 * v.mean)) / (m.spread * Math.sqrt(2 * Math.PI));
        pts.push(t.f2(px(u)) + "," + t.f2(py(Math.min(h, top))));
      }
      out += '<polyline points="' + pts.join(" ") + '" fill="none" stroke="#B45309" stroke-width="2"/>';
      out += '<line x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '" stroke="#374151" stroke-width="1.6"/>';
      out += '<text class="lab" x="' + X0 + '" y="24" text-anchor="start">' + (vi ? "xác suất, phần trăm" : "chance in percent") + "</text>";
      out += '<text class="lab" x="' + X1 + '" y="24" text-anchor="end" style="fill:#B45309">' + (vi ? "đường: đường cong hình chuông" : "line: bell curve") + "</text>";
      out += '<text class="lab" x="' + ((X0 + X1) / 2) + '" y="306" text-anchor="middle">' + (vi ? "số đếm" : "clicks") + "</text>";
      return '<rect class="bg" x="0" y="0" width="440" height="320"/>' + out;
    },
  };
})());

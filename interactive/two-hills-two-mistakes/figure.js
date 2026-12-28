/* P10, Chapter 4: net counts without and with a source for a background of 200 counts; you push the line and the source; see figure.yaml. */
chbFigure("two-hills-two-mistakes", (function () {
  var B = 200, X0 = 20, X1 = 424, Y0 = 262, Y1 = 62, LO = -70, HI = 230, S0 = Math.sqrt(2 * B);
  function bell(u, m, s) { return Math.exp(-(u - m) * (u - m) / (2 * s * s)) / (s * Math.sqrt(2 * Math.PI)); }
  function above(z) {                                                     // the share of a bell curve above z spreads, Simpson's rule
    var n = 800, h = z / n, sum = bell(0, 0, 1) + bell(z, 0, 1), i;
    for (i = 1; i < n; i++) sum += (i % 2 ? 4 : 2) * bell(i * h, 0, 1);
    return 0.5 - sum * h / 3;
  }
  function px(u) { return X0 + (X1 - X0) * (u - LO) / (HI - LO); }
  function py(q) { return Y0 - (Y0 - Y1) * q / 0.0205; }
  return {
    view: "0 0 440 320",
    model: function (v) {
      var a = 100 * above(v.line / S0), b = 100 * above((v.source - v.line) / Math.sqrt(v.source + 2 * B));
      return { alarm: a, miss: b, say: a <= 5 && b <= 5 ? "both" : a <= 5 ? "misses" : b <= 5 ? "alarms" : "neither" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s1 = Math.sqrt(v.source + 2 * B), out = "", u;
      function path(f, a, b, shut) {
        var p = [], k, w;
        for (k = 0; k <= 120; k++) { w = a + (b - a) * k / 120; p.push(t.f2(px(w)) + " " + t.f2(py(f(w)))); }
        return "M" + (shut ? t.f2(px(a)) + " " + Y0 + "L" : "") + p.join("L") + (shut ? "L" + t.f2(px(b)) + " " + Y0 + "Z" : "");
      }
      function no(w) { return bell(w, 0, S0); }
      function yes(w) { return bell(w, v.source, s1); }
      out += '<path d="' + path(yes, LO, v.line, true) + '" fill="#D79A6B" fill-opacity="0.85"/>';
      out += '<path d="' + path(no, v.line, HI, true) + '" fill="#E08AA0" fill-opacity="0.85"/>';
      out += '<path d="' + path(no, LO, HI, false) + '" fill="none" stroke="#6B7280" stroke-width="2.4"/>';
      out += '<path d="' + path(yes, LO, HI, false) + '" fill="none" stroke="#B45309" stroke-width="2.4"/>';
      out += '<line x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '" stroke="#374151" stroke-width="1.6"/>';
      for (u = -50; u <= 200; u += 50) out += '<text class="lab" x="' + t.f2(px(u)) + '" y="' + (Y0 + 18) + '" text-anchor="middle">' + (u < 0 ? "\u2212" + -u : u) + "</text>";
      out += '<line x1="' + t.f2(px(v.line)) + '" y1="' + Y0 + '" x2="' + t.f2(px(v.line)) + '" y2="46" stroke="#111827" stroke-width="2.6"/>';
      out += '<text class="lab" x="' + X0 + '" y="22" text-anchor="start" style="fill:#4B5563">' + (vi ? "xám: không có nguồn" : "grey: no source") + "</text>";
      out += '<text class="lab" x="' + X1 + '" y="22" text-anchor="end" style="fill:#B45309">' + (vi ? "cam: có nguồn" : "orange: with a source") + "</text>";
      out += '<text class="lab" x="' + ((X0 + X1) / 2) + '" y="306" text-anchor="middle">' + (vi ? "số đếm sau khi trừ phông" : "net count, in clicks") + "</text>";
      return '<rect class="bg" x="0" y="0" width="440" height="320"/>' + out;
    },
  };
})());

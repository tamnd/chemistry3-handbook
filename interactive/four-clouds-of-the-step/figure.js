/* I3, chapter 12: four clouds in the step that makes a chain longer; see figure.yaml. */
chbFigure("four-clouds-of-the-step", (function () {
  var W = 460, H = 290, GRAY = "#475569", NEW = "#1D4ED8", FREE = "#0F766E", M = [230, 232], S = 66;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(p, q, hex, wide, dash) { return '<line x1="' + p[0].toFixed(1) + '" y1="' + p[1].toFixed(1) + '" x2="' + q[0].toFixed(1) + '" y2="' + q[1].toFixed(1) + '" stroke-width="' + wide + '" ' + ink("stroke", hex) + (dash ? ' stroke-dasharray="6 5"' : "") + "/>"; }
  function ball(p, r, hex) { return '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + r + '" stroke="var(--paper, #fff)" stroke-width="1" ' + ink("fill", hex) + "/>"; }
  function at(x, y) { return [M[0] + S * x, M[1] - S * y]; }
  function shape(pts, full) {
    var d = "M" + pts.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("L") + "Z";
    return full ? '<path d="' + d + '" fill-opacity="0.35" ' + ink("fill", NEW) + "/>" : '<path d="' + d + '" fill="none" stroke-width="2" stroke-dasharray="5 4" ' + ink("stroke", FREE) + "/>";
  }
  function lobe(o, way, long, wide, full) {
    var pts = [], k, t, s, a, b, u = [Math.cos(way * Math.PI / 180), Math.sin(way * Math.PI / 180)];
    for (k = 0; k < 48; k++) {
      t = 2 * Math.PI * k / 48; s = (1 - Math.cos(t)) / 2; a = S * long * s; b = S * wide * 0.625 * Math.sin(t) * (0.25 + 0.75 * s);
      pts.push([o[0] + a * u[0] - b * u[1], o[1] - a * u[1] - b * u[0]]);
    }
    return shape(pts, full);
  }
  function lens(p, q) {
    var pts = [], k, t, d = Math.hypot(q[0] - p[0], q[1] - p[1]), u = [(q[0] - p[0]) / d, (q[1] - p[1]) / d], c = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2];
    for (k = 0; k < 48; k++) { t = 2 * Math.PI * k / 48; pts.push([c[0] - 0.66 * d * Math.cos(t) * u[0] - 33 * Math.sin(t) * u[1], c[1] - 0.66 * d * Math.cos(t) * u[1] + 33 * Math.sin(t) * u[0]]); }
    return shape(pts, true);
  }
  function pair(p, q) {
    var d = Math.hypot(q[0] - p[0], q[1] - p[1]), u = [6 * (q[0] - p[0]) / d, 6 * (q[1] - p[1]) / d], c = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2];
    return ball([c[0] - u[0], c[1] - u[1]], 4.5, NEW) + ball([c[0] + u[0], c[1] + u[1]], 4.5, NEW);
  }
  function tail(p) {
    var d = "M" + p[0] + " " + p[1], k;
    for (k = 1; k < 25; k++) d += "L" + (p[0] - 2.8 * k).toFixed(1) + " " + (p[1] - 1 * k + 6 * Math.sin(k * Math.PI / 6)).toFixed(1);
    return '<path d="' + d + '" fill="none" stroke-width="3" ' + ink("stroke", GRAY) + "/>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { count: v.step === 3 ? 14 : 16, say: ["lies", "moves", "longer"][v.step - 1] }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', a = at(-1.02, 1.07), p, q;
      if (v.step === 1) { p = at(0.68, 2.05); q = at(1.62, 1.12); out += lobe(M, 134, 1.5, 0.8, true) + lobe(M, 52, 1.55, 0.85, false) + lens(p, q) + lobe(p, 125, 0.95, 0.6, false) + line(p, q, GRAY, 4); }
      if (v.step === 2) { p = at(0.12, 2.3); q = at(1.38, 1.4); out += line(M, a, NEW, 3, true) + line(a, p, NEW, 3, true) + line(M, q, NEW, 3, true) + line(p, q, GRAY, 4) + pair(a, p) + pair(M, q); }
      if (v.step === 3) { p = at(0.3, 2.35); q = at(1.3, 1.35); a = at(-0.9, 2.75); out += lobe(M, 134, 1.5, 0.8, false) + line(M, q, NEW, 4) + line(p, q, GRAY, 4) + line(p, a, NEW, 4); }
      out += tail(a) + ball(a, 10, GRAY) + ball(p, 10, NEW) + ball(q, 10, NEW) + ball(M, 21, "#64748B") + '<text class="num" x="' + M[0] + '" y="' + (M[1] + 5) + '" text-anchor="middle" style="fill:#fff">Zr</text>';
      out += text(16, 26, v.step + ". " + (vi ? ["trước", "trên đèo", "sau"] : ["before", "in the pass", "after"])[v.step - 1], "start");
      out += '<path d="M330 236h26v14h-26Z" fill-opacity="0.35" ' + ink("fill", NEW) + "/>" + text(364, 248, vi ? "đám mây đầy" : "full cloud", "start");
      out += '<path d="M330 262h26v14h-26Z" fill="none" stroke-width="2" stroke-dasharray="5 4" ' + ink("stroke", FREE) + "/>" + text(364, 274, vi ? "đám mây trống" : "empty cloud", "start");
      return out;
    },
  };
})());

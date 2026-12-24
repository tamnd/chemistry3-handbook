/* A2, chapter 8: two coupled nuclei whose signals come closer; see figure.yaml. */
chbFigure("roof-slider", (function () {
  var W = 460, H = 250, X0 = 20, X1 = 440, Y0 = 200, TOP = 165, MOST = 120;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function px(f) { return X0 + (X1 - X0) * (MOST - f) / (2 * MOST); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var D = Math.sqrt(v.distance * v.distance + v.step * v.step), q = v.step / D, ratio = v.distance / v.step;       // eq:cpl-two-spins
      return { split: D, ratio: ratio, outer: (1 - q) / (1 + q), low: 1 - q, high: 1 + q, say: v.distance === 0 ? "one" : ratio >= 10 ? "count" : ratio >= 4 ? "care" : "stop" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', o = (m.split + v.step) / 2, n = (m.split - v.step) / 2, pts = "", i, f, y;
      var lines = [[o, m.low], [n, m.high], [-n, m.high], [-o, m.low]], places = [];
      out += line("axis", X0, Y0, X1, Y0);
      for (f = -100; f <= 100; f += 50) out += line("tick", px(f), Y0, px(f), Y0 + 4) + text("num", px(f), Y0 + 18, (f < 0 ? "−" : "") + t.num(Math.abs(f), 0));
      for (i = 0; i <= 480; i++) places.push(MOST - i / 2);
      lines.forEach(function (l) { for (i = -24; i <= 24; i++) places.push(l[0] + i / 6); });
      places.sort(function (a, b) { return b - a; });
      places.forEach(function (at, k) {
        y = 0;
        lines.forEach(function (l) { y += l[1] * 0.25 / (Math.pow(at - l[0], 2) + 0.25); });                             // each line is 1 Hz wide
        pts += (k ? "L" : "M") + t.f2(px(at)) + " " + t.f2(Y0 - TOP * y / 4);
      });
      out += '<path fill="none" stroke-width="1.6" ' + ink("stroke", "#1D4ED8") + ' d="' + pts + '"/>';
      if (v.distance >= 12) {                                                                                          // the two slopes of the roof
        out += line("", px(o), Y0 - TOP * m.low / 4 - 8, px(n), Y0 - TOP * m.high / 4 - 8, ' stroke-width="1.6" ' + ink("stroke", "#B45309"));
        out += line("", px(-o), Y0 - TOP * m.low / 4 - 8, px(-n), Y0 - TOP * m.high / 4 - 8, ' stroke-width="1.6" ' + ink("stroke", "#B45309"));
      }
      return out + text("num", (X0 + X1) / 2, 242, vi ? "khoảng cách đến chính giữa, Hz" : "distance from the middle, Hz");
    },
  };
})());

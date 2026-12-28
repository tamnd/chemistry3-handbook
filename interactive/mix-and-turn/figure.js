/* P1, chapter 12: two equal mixes of s and p on one atom, and the angle between them; see figure.yaml. */
chbFigure("mix-and-turn", (function () {
  var W = 400, H = 240, CX = 200, CY = 156, K = 31, UP = "#B3471B", DOWN = "#0F6868";

  function mix(kind, hex, part) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " " + part + '%, var(--ink, #1a1a1a))"'; }
  function height(w, u) { return Math.sqrt(w) + Math.sqrt(3 * (1 - w)) * Math.cos(u); }

  /* One lobe: the directions u from a to b, measured from an axis that stands at the angle at from the vertical. */
  function lobe(w, at, a, b, t) {
    var d = "", n = 60, i, u, r;
    for (i = 0; i <= n; i++) {
      u = a + (b - a) * i / n;
      r = K * Math.pow(height(w, u), 2);
      d += (i ? "L" : "M") + t.f2(CX + r * Math.sin(at + u)) + " " + t.f2(CY - r * Math.cos(at + u));
    }
    return d + "Z";
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = v.s / 100, c = Math.max(-1, -w / (1 - w)), say;
      say = v.s < 1 ? "bare" : v.s < 24 ? "little" : v.s < 27 ? "sp3" : v.s < 32 ? "more" : v.s < 35 ? "sp2" : v.s < 50 ? "more" : "sp";
      return { w: w, turn: Math.acos(c), angle: Math.acos(c) * 180 / Math.PI, front: 50 * (1 + Math.sqrt(3 * w * (1 - w))), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], half = m.turn / 2, R = 118, node;
      node = Math.acos(-Math.sqrt(m.w / (3 * (1 - m.w))));
      [-half, half].forEach(function (at) {
        out.push("<path " + mix("fill", UP, 80) + ' fill-opacity="0.5" d="' + lobe(m.w, at, node, 2 * Math.PI - node, t) + '"/>');
        out.push("<path " + mix("fill", DOWN, 80) + ' fill-opacity="0.45" d="' + lobe(m.w, at, -node, node, t) + '"/>');
      });
      [-half, half].forEach(function (at) {
        out.push('<line stroke="currentColor" stroke-width="1.2" stroke-dasharray="5 4" x1="' + CX + '" y1="' + CY + '" x2="' + t.f2(CX + R * Math.sin(at)) + '" y2="' + t.f2(CY - R * Math.cos(at)) + '"/>');
      });
      var x = 34 * Math.sin(half), y = 34 * Math.cos(half);
      out.push('<path fill="none" stroke="currentColor" stroke-width="1.6" d="M' + t.f2(CX - x) + " " + t.f2(CY - y) + "A34 34 0 0 1 " + t.f2(CX + x) + " " + t.f2(CY - y) + '"/>');
      out.push('<circle fill="currentColor" cx="' + CX + '" cy="' + CY + '" r="3.5"/>');
      out.push('<text class="lab" x="' + CX + '" y="22" text-anchor="middle">' + m.angle.toFixed(1) + "°</text>");
      return decimals(out.join(""), t);
    },
  };
})());

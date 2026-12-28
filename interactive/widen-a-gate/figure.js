/* B2, chapter 13: three gates in a row with the resistances 12, 3 and 3, and a start that stays at 180. The sliders say how many times as
   much there is of each enzyme. The still twin is figs/B2/b2-13-ten-times-the-enzyme.py. */
chbFigure("widen-a-gate", (function () {
  var W = 440, H = 290, REST = [12, 3, 3], START = 180, INKS = ["#B45309", "#1D4ED8", "#15803D"], X0 = 44, ROOM = 94, Y0 = 190, TOP = 32;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))'; }
  function row(v) {
    var r = [REST[0] / v.one, REST[1] / v.two, REST[2] / v.three], all = r[0] + r[1] + r[2], j = START / all, at = [START];
    r.forEach(function (x) { at.push(at[at.length - 1] - j * x); });
    return { j: j, at: at, share: r.map(function (x) { return x / all; }) };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = row(v), top = Math.max.apply(null, q.share);
      return { flux: q.j, c1: q.share[0], c2: q.share[1], c3: q.share[2], say: top > 0.6 ? "one" : "shared" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f2 = t.f2, q = row(v), wide = [v.one / 40, v.two / 10, v.three / 10], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, gap, h, u;
      out.push('<text class="lab" x="10" y="18">' + (vi ? "lượng chất trong mỗi căn phòng, và ba cổng" : "the amount in each room, and the three gates") + "</text>");
      for (k = 0; k < 4; k++) {
        x = X0 + k * ROOM;
        h = (Y0 - TOP) * Math.max(0, q.at[k]) / START;
        out.push('<rect x="' + (x + 3) + '" y="' + f2(Y0 - h) + '" width="' + (ROOM - 6) + '" height="' + f2(h) + '" style="' + ink("fill", "#FBBF24") + ';opacity:0.35"/>');
        out.push('<text class="num" x="' + (x + ROOM / 2) + '" y="' + (Y0 + 17) + '" text-anchor="middle">' + Math.round(Math.max(0, q.at[k])) + "</text>");
      }
      out.push('<line x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X0 + 4 * ROOM) + '" y2="' + Y0 + '" stroke-width="1.2" style="' + ink("stroke", "#6B7280") + '"/>');
      for (k = 0; k < 3; k++) {
        x = X0 + (k + 1) * ROOM;
        gap = 4 + 0.72 * (Y0 - TOP) * Math.sqrt(Math.min(1, wide[k]));
        u = (TOP + Y0) / 2;
        out.push('<path d="M' + x + " " + TOP + "V" + f2(u - gap / 2) + "M" + x + " " + f2(u + gap / 2) + "V" + Y0 + '" fill="none" stroke-width="4.5" style="' + ink("stroke", INKS[k]) + '"/>');
      }
      x = X0;
      out.push('<text class="lab" x="10" y="232">' + (vi ? "các phần của quyền kiểm soát" : "the shares of control") + "</text>");
      for (k = 0; k < 3; k++) {
        h = 4 * ROOM * q.share[k];
        out.push('<rect x="' + f2(x) + '" y="242" width="' + f2(h) + '" height="28" stroke-width="1.2" style="' + ink("fill", INKS[k]) + ";fill-opacity:0.45;" + ink("stroke", INKS[k]) + '"/>');
        if (h > 24) out.push('<text class="num" x="' + f2(x + h / 2) + '" y="260" text-anchor="middle">' + (k + 1) + "</text>");
        x += h;
      }
      return out.join("");
    },
  };
})());

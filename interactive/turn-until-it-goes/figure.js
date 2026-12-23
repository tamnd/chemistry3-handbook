/* O1, chapter 9: a bromide seen along one bond. The reader turns the carbon atom behind until H and Br stand opposite. */
chbFigure("turn-until-it-goes", (function () {
  var W = 420, H = 250, CX = 150, CY = 122, R = 38, GO = "#7C3AED", OUT = "#B45309";
  // the groups in front after Br, and those behind after H, all with the clock
  var F = [["CH₃", "CH₃"], ["Ph", "CH₃"], ["Ph", "CH₃"]], B = [["CH₃", "CH₃"], ["Ph", "CH₃"], ["CH₃", "Ph"]], FORM = ["open", "open-e", "open-z"];
  function gap(a) { a = ((a % 360) + 360) % 360; return a > 180 ? 360 - a : a; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = gap(v.angle);
      return { gap: g, say: g === 180 ? FORM[v.pick - 1] : g === 0 ? "same" : g > 150 ? "near" : "closed" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], open = m.gap === 180;
      function at(deg, r) { var a = deg * Math.PI / 180; return [CX + r * Math.sin(a), CY - r * Math.cos(a)]; }
      function hand(deg, from, to, word, fill) {
        var p = at(deg, from), q = at(deg, to), l = at(deg, to + 15);
        out.push('<line class="line" style="stroke-width:2.2" x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0]) + '" y2="' + t.f2(q[1]) + '"/>');
        if (fill) { out.push('<circle class="atom" cx="' + t.f2(l[0]) + '" cy="' + t.f2(l[1]) + '" r="13" fill="' + fill + '"/>'); }
        out.push("<text " + (fill ? 'fill="#FFFFFF"' : 'class="lab"') + ' font-size="13" x="' + t.f2(l[0]) + '" y="' + t.f2(l[1] + 4.6) + '" text-anchor="middle">' + word + "</text>");
      }
      hand(v.angle, R, 88, "H", GO);
      B[v.pick - 1].forEach(function (w, k) { hand(v.angle + 120 * (k + 1), R, 88, w); });
      out.push('<circle class="body" cx="' + CX + '" cy="' + CY + '" r="' + R + '"/>');
      hand(0, 0, 58, "Br", OUT);
      F[v.pick - 1].forEach(function (w, k) { hand(120 * (k + 1), 0, 58, w); });
      out.push('<text class="lab" x="300" y="112" text-anchor="start" font-size="15">' + t.num(m.gap, 0) + "°</text>");
      out.push('<text x="300" y="136" text-anchor="start" font-size="15" fill="' + (open ? "#0F766E" : "#BE123C") + '">' + (open ? (vi ? "đường mở" : "way open") : (vi ? "đường đóng" : "way closed")) + "</text>");
      return out.join("");
    },
  };
})());

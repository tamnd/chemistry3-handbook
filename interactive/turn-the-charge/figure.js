/* Q1, chapter 8: the three costs of helium when the size of the cloud changes; see figure.yaml. */
chbFigure("turn-the-charge", (function () {
  var W = 460, H = 280, X0 = 196, X1 = 380, LOW = 0.8, HIGH = 2.6, Y0 = 118, UNIT = 11, CX = 84, CY = 128;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function bills(z) { return [z * z, -4 * z, 0.625 * z, z * z - 4 * z + 0.625 * z]; }           // eq:hli-three-bills with Z = 2
  var COLOUR = ["#BE123C", "#0F766E", "#B45309", "#1F2328"], EN = ["motion", "pull", "push", "sum"], VI = ["chuyển động", "hút", "đẩy", "tổng"];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = bills(v.zeta), off = v.zeta - 1.6875;
      return { motion: b[0], pull: b[1], push: b[2], sum: b[3], say: Math.abs(off) < 0.02 ? "best" : off > 0 ? "narrow" : "wide" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, j, z, r, pts, end;
      function px(z) { return X0 + (X1 - X0) * (z - LOW) / (HIGH - LOW); }
      function py(e) { return Y0 - UNIT * e; }
      for (i = 0; i < 14; i++) {                                    // rings where the density has fallen to the same parts
        r = 46 * (1 - i / 14) * 1.35 / v.zeta;
        out += '<circle fill-opacity="0.09" ' + ink("fill", "#6D28D9") + ' cx="' + CX + '" cy="' + CY + '" r="' + t.f2(r) + '"/>';
      }
      out += '<circle fill="#0B1020" cx="' + (CX - 4) + '" cy="' + CY + '" r="4.5"/><circle fill="#0B1020" cx="' + (CX + 4) + '" cy="' + CY + '" r="4.5"/>';
      out += text("num", CX, 262, vi ? "đám mây, 2 proton" : "the cloud, 2 protons");
      for (i = -10; i <= 5; i += 5) out += line("grid", X0, py(i), X1, py(i)) + text("num", X0 - 6, py(i) + 4, (i < 0 ? "−" : "") + Math.abs(i), "end");
      out += line("axis", X0, py(-11.4), X0, py(7.4)) + line("axis", X0, py(0), X1, py(0)) + line("axis", X0, py(-11.4), X1, py(-11.4));
      for (i = 2; i <= 5; i++) out += line("tick", px(i / 2), py(-11.4), px(i / 2), py(-11.4) + 4) + text("num", px(i / 2), py(-11.4) + 18, t.num(i / 2, i % 2 ? 1 : 0));
      out += line("", px(v.zeta), py(-11.4), px(v.zeta), py(7.4), ' stroke-width="1.2" stroke-dasharray="3 3" ' + ink("stroke", "#1F2328"));
      for (j = 0; j < 4; j++) {
        pts = "";
        for (i = 0; i <= 90; i++) { z = LOW + (HIGH - LOW) * i / 90; pts += (i ? "L" : "M") + t.f2(px(z)) + " " + t.f2(py(bills(z)[j])); }
        end = py(bills(HIGH)[j]);
        out += '<path fill="none" stroke-width="' + (j === 3 ? 2.8 : 1.8) + '" ' + ink("stroke", COLOUR[j]) + ' d="' + pts + '"/>';
        out += '<circle r="4" ' + ink("fill", COLOUR[j]) + ' cx="' + t.f2(px(v.zeta)) + '" cy="' + t.f2(py(bills(v.zeta)[j])) + '"/>' + text("num", X1 + 5, end + 4, (vi ? VI : EN)[j], "start");
      }
      return out + text("num", X0 - 22, 20, vi ? "năng lượng, hartree" : "energy, hartree", "start") + text("num", X1 + 14, py(-11.4) + 18, "ζ", "start");
    },
  };
})());

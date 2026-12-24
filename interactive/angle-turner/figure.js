/* A2, chapter 8: two C-H bonds seen along the C-C bond, and the step that belongs to their angle; see figure.yaml. */
chbFigure("angle-turner", (function () {
  var W = 460, H = 250, CX = 104, CY = 122, R = 42, L = 70, X0 = 238, X1 = 440, Y0 = 200, TOP = 160, MOST = 12;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function step(a) { var u = Math.cos(a * Math.PI / 180); return 7.76 * u * u - 1.1 * u + 1.4; }                   // eq:cpl-karplus
  function px(a) { return X0 + (X1 - X0) * a / 180; }
  function py(j) { return Y0 - TOP * j / MOST; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var j = step(v.angle);
      return { step: j, say: j >= 7 ? (v.angle > 90 ? "opposite" : "same") : j < 3 ? "small" : "middle" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', front = "#1D4ED8", back = "#6D28D9", pts = "", k, a, s, c, j;
      function arm(angle, from, hex, wide) {
        s = Math.sin(angle * Math.PI / 180); c = Math.cos(angle * Math.PI / 180);
        return line("", CX + from * s, CY - from * c, CX + L * s, CY - L * c, ' stroke-linecap="round" stroke-width="' + wide + '" ' + ink("stroke", hex));
      }
      function letter(angle, hex) { s = Math.sin(angle * Math.PI / 180); c = Math.cos(angle * Math.PI / 180); return text("lab", CX + (L + 14) * s, CY - (L + 14) * c + 5, "H", "middle", " " + ink("fill", hex)); }
      for (k = 0; k < 3; k++) out += arm(120 * k, R, k ? "#6B7280" : back, k ? 1.6 : 3.4);                          // the carbon atom behind stays still
      out += '<circle class="bg" cx="' + CX + '" cy="' + CY + '" r="' + R + '"/><circle fill="none" stroke-width="1.6" ' + ink("stroke", "#1F2328") + ' cx="' + CX + '" cy="' + CY + '" r="' + R + '"/>';
      for (k = 0; k < 3; k++) out += arm(v.angle + 120 * k, 0, k ? "#6B7280" : front, k ? 1.6 : 3.4);              // the one in front turns
      if (v.angle >= 15) out += letter(0, back);
      out += letter(v.angle, front);
      out += text("num", CX, 244, vi ? "xanh dương: phía trước, tím: phía sau" : "blue: in front, violet: behind");
      for (j = 0; j <= MOST; j += 4) out += line("grid", X0, py(j), X1, py(j)) + text("num", X0 - 6, py(j) + 4, t.num(j, 0), "end");
      for (a = 0; a <= 180; a += 60) out += line("tick", px(a), Y0, px(a), Y0 + 4) + text("num", px(a), Y0 + 18, t.num(a, 0) + "°");
      out += line("axis", X0, Y0, X1, Y0) + line("axis", X0, Y0, X0, 32);
      for (a = 0; a <= 180; a += 2) pts += (a ? "L" : "M") + t.f2(px(a)) + " " + t.f2(py(step(a)));
      out += '<path fill="none" stroke-width="2" ' + ink("stroke", "#1F2328") + ' d="' + pts + '"/>';
      out += '<circle r="5.5" ' + ink("fill", "#0F766E") + ' cx="' + t.f2(px(v.angle)) + '" cy="' + t.f2(py(m.step)) + '"/>';
      return out + text("num", X0 - 20, 20, vi ? "bước J, Hz" : "step J, Hz", "start") + text("num", (X0 + X1) / 2, 240, vi ? "góc nhị diện" : "dihedral angle");
    },
  };
})());

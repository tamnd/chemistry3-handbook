/* Q2, chapter 7: butane is turned about its middle bond, on the fitted curve and with GFN2-xTB; see figure.yaml. */
chbFigure("butane-turns", (function () {
  var W = 500, H = 270, X0 = 40, X1 = 308, Y0 = 222, Y1 = 30, CX = 412, CY = 112, INK = "#1F2937", TEAL = "#0F6868", RED = "#BE123C", GREY = "#6B7280";
  var TERMS = [242, 43, 1146, 40, -6, -36];
  /* GFN2-xTB at 0, 15, ... 180 degrees, kJ/mol above anti: data/Q2/butane-turn/extract/cheap.csv */
  var FAST = [20.691, 18.027, 12.014, 6.101, 2.872, 2.837, 5.397, 9.014, 10.741, 9.14, 5.262, 1.513, 0];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function fitted(a) {
    var x = (a - 180) * Math.PI / 180, s = 0, k;
    for (k = 0; k < 6; k += 1) s += 0.01196266 * TERMS[k] / 2 * (1 - Math.cos((k + 1) * x));
    return s;
  }
  function px(a) { return X0 + (X1 - X0) * (a + 180) / 360; }
  function py(e) { return Y0 - (Y0 - Y1) * e / 22; }
  function arm(a, r0, r1) { var t = a * Math.PI / 180; return [CX + r0 * Math.sin(t), CY - r0 * Math.cos(t), CX + r1 * Math.sin(t), CY - r1 * Math.cos(t)]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = Math.abs(v.angle), k = 109.5 * Math.PI / 180, b = 153, c = Math.cos(k), s = Math.sin(k), t = a * Math.PI / 180;
      var x = b - 2 * b * c, y = b * s - b * s * Math.cos(t), z = b * s * Math.sin(t);
      return {
        line: fitted(a), fast: FAST[Math.round(a / 15)], apart: Math.sqrt(x * x + y * y + z * z),
        say: a === 180 ? "anti" : a === 0 ? "top" : a === 60 || a === 75 ? "gauche" : a === 120 ? "pass" : a < 120 ? "to-gauche" : "to-anti",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, d = "", p, q, f;
      var back = v.angle + (v.angle % 120 === 0 ? 9 : 0);         /* a little to the side, so that both can be seen */
      out += line("axis", X0, Y0, X1, Y0) + line("axis", X0, Y0, X0, Y1 - 4);
      for (i = -180; i <= 180; i += 60) out += line("tick", px(i), Y0, px(i), Y0 + 5) + text("num", px(i), Y0 + 19, String(i).replace("-", "\u2212"));
      for (i = 0; i <= 20; i += 5) out += line("tick", X0 - 5, py(i), X0, py(i)) + text("num", X0 - 9, py(i) + 4, String(i), "end");
      out += text("num", (X0 + X1) / 2, 260, vi ? "góc của liên kết giữa, độ" : "angle of the middle bond, degrees") + text("num", 6, 14, vi ? "năng lượng so với dạng anti, kJ/mol" : "energy above anti, kJ/mol", "start");
      for (i = -180; i <= 180; i += 3) d += (i > -180 ? "L" : "M") + px(i).toFixed(1) + " " + py(fitted(i)).toFixed(1);
      out += '<path fill="none" d="' + d + '" stroke-width="2.2" ' + ink("stroke", INK) + "/>";
      for (i = -180; i <= 180; i += 15) out += '<circle cx="' + px(i).toFixed(1) + '" cy="' + py(FAST[Math.abs(i) / 15]).toFixed(1) + '" r="3.2" fill="none" stroke-width="1.5" ' + ink("stroke", TEAL) + "/>";
      out += line("", px(v.angle), Y0, px(v.angle), py(m.line), ' stroke-width="1" stroke-dasharray="3 3" ' + ink("stroke", RED));
      out += '<circle cx="' + px(v.angle).toFixed(1) + '" cy="' + py(m.line).toFixed(1) + '" r="5.5" ' + ink("fill", RED) + "/>";
      out += text("num", CX, 14, vi ? "nhìn dọc theo liên kết giữa" : "seen along the middle bond");
      for (i = 0; i < 3; i += 1) {        /* the carbon at the back, then the one in front */
        f = i === 0; p = arm(back + 120 * i, 30, f ? 56 : 44); q = arm(back + 120 * i, 0, f ? 66 : 54);
        out += line("", p[0], p[1], p[2], p[3], ' stroke-width="' + (f ? 5 : 2) + '" ' + ink("stroke", f ? RED : GREY));
        out += '<circle cx="' + q[2].toFixed(1) + '" cy="' + q[3].toFixed(1) + '" r="' + (f ? 11 : 6) + '" ' + (f ? ink("fill", RED) : 'fill="none" stroke-width="1.4" ' + ink("stroke", GREY)) + "/>";
      }
      out += '<circle cx="' + CX + '" cy="' + CY + '" r="30" fill="none" stroke-width="2" ' + ink("stroke", INK) + "/>";
      for (i = 0; i < 3; i += 1) {
        f = i === 0; p = arm(120 * i, 0, f ? 56 : 44); q = arm(120 * i, 0, f ? 66 : 54);
        out += line("", p[0], p[1], p[2], p[3], ' stroke-width="' + (f ? 5 : 2) + '" ' + ink("stroke", INK));
        out += '<circle cx="' + q[2].toFixed(1) + '" cy="' + q[3].toFixed(1) + '" r="' + (f ? 11 : 6) + '" ' + (f ? ink("fill", INK) : 'fill="none" stroke-width="1.4" ' + ink("stroke", INK)) + "/>";
      }
      out += '<circle cx="332" cy="214" r="6" ' + ink("fill", INK) + "/>" + text("num", 344, 218, vi ? "CH₃ ở phía trước" : "CH₃ in front", "start");
      out += '<circle cx="332" cy="234" r="6" ' + ink("fill", RED) + "/>" + text("num", 344, 238, vi ? "CH₃ ở phía sau" : "CH₃ at the back", "start");
      return out;
    },
  };
})());

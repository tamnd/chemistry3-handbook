/* Q1, chapter 6: a determinant of three states at three fixed places; see figure.yaml. */
chbFigure("fill-the-determinant", (function () {
  var W = 460, H = 240, AT = [0.2, 0.45, 0.7], PURPLE = "#6D28D9", RED = "#BE123C";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function psi(j, x) { return Math.SQRT2 * Math.sin(j * Math.PI * x); }
  function det(m) {
    return m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
  }
  function same(st, k) { return st.filter(function (j) { return j === st[k]; }).length > 1; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var st = [Math.round(v.a), Math.round(v.b), Math.round(v.c)], twice = same(st, 0) || same(st, 1);
      return { value: twice ? 0 : det(AT.map(function (x) { return st.map(function (j) { return psi(j, x); }); })), energy: st[0] * st[0] + st[1] * st[1] + st[2] * st[2],
        say: twice ? "zero" : st[0] < st[1] && st[1] < st[2] ? "row" : "order" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", st = [Math.round(v.a), Math.round(v.b), Math.round(v.c)], out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, k, y, n, z;
      out += line("axis", 30, 20, 30, 200) + line("axis", 170, 20, 170, 200) + line("axis", 30, 200, 170, 200);
      for (i = 1; i < 5; i++) {                                    // the levels, 10 points for the energy of level 1
        y = 200 - 10 * i * i; n = st.filter(function (j) { return j === i; }).length;
        out += line(n ? "" : "tick", 32, y, 168, y, n ? ' stroke-width="2.4" ' + ink("stroke", n > 1 ? RED : PURPLE) : ' stroke-dasharray="3 3"') + text("num", 22, y + 4, String(i), "end");
        if (n > 1) out += text("num", 176, y + 4, "\u00d7" + n, "start");
      }
      for (i = 0; i < 3; i++) out += '<circle r="5" ' + ink("fill", PURPLE) + ' cx="' + (30 + 140 * AT[i]) + '" cy="200"/>' + text("num", 30 + 140 * AT[i], 218, String(i + 1));
      for (k = 0; k < 3; k++) {
        if (same(st, k)) out += '<rect stroke="none" fill-opacity="0.16" ' + ink("fill", RED) + ' x="' + (222 + 52 * k) + '" y="58" width="48" height="96"/>';
        out += text("num", 246 + 52 * k, 48, (vi ? "mức " : "state ") + st[k]);
        for (i = 0; i < 3; i++) { z = psi(st[k], AT[i]); out += text("num", 246 + 52 * k, 82 + 30 * i, (z < 0 ? "\u2212" : "") + Math.abs(z).toFixed(2)); }
      }
      out += line("axis", 216, 58, 216, 154) + line("axis", 380, 58, 380, 154) + text("num", 394, 111, "=");
      z = m.value;
      return decimals(out + text("lab", 426, 112, Math.abs(z) < 0.005 ? "0" : (z < 0 ? "\u2212" : "") + Math.abs(z).toFixed(2)) + text("num", 298, 190, vi ? "một hàng cho mỗi electron" : "a row for each electron") + text("num", 298, 208, vi ? "một cột cho mỗi trạng thái" : "a column for each state"), t);
    },
  };
})());

/* Q1, chapter 2: the chance to find the electron in a window of a box with hard walls; see figure.yaml. */
chbFigure("chance-in-a-window", (function () {
  var W = 460, H = 250, X0 = 40, X1 = 430, Y0 = 200, TOP = 150;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function upTo(j, u) { return u - Math.sin(2 * Math.PI * j * u) / (2 * Math.PI * j); }      // the chance from the left wall to u, eq:box-chance
  function ends(v) { return [Math.max(0, v.middle - v.width / 2), Math.min(1, v.middle + v.width / 2)]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = ends(v), m = { chance: upTo(v.j, e[1]) - upTo(v.j, e[0]), part: e[1] - e[0] };
      m.say = m.chance > 1.1 * m.part ? "more" : m.chance < 0.9 * m.part ? "less" : "even";
      return m;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', e = ends(v), i, u, pts = "", area;
      function px(u) { return X0 + (X1 - X0) * u; }
      function py(u) { return Y0 - TOP * Math.pow(Math.sin(v.j * Math.PI * u), 2); }
      area = "M" + t.f2(px(e[0])) + " " + Y0;
      for (i = 0; i <= 200; i++) { u = e[0] + (e[1] - e[0]) * i / 200; area += "L" + t.f2(px(u)) + " " + t.f2(py(u)); }
      out += '<path fill-opacity="0.45" ' + ink("fill", "#B45309") + ' d="' + area + "L" + t.f2(px(e[1])) + " " + Y0 + 'Z"/>';
      for (i = 0; i <= 480; i++) pts += (i ? "L" : "M") + t.f2(px(i / 480)) + " " + t.f2(py(i / 480));
      out += '<path fill="none" stroke-width="2.2" ' + ink("stroke", "#1D4ED8") + ' d="' + pts + '"/>';
      out += line("axis", X0, Y0, X1, Y0) + line("axis", X0, Y0, X0, 24, ' stroke-width="3"') + line("axis", X1, Y0, X1, 24, ' stroke-width="3"');
      e.forEach(function (u) { out += line("", px(u), Y0 + 6, px(u), 34, ' stroke-width="1.6" ' + ink("stroke", "#B45309")); });
      out += text("num", X0, Y0 + 20, "0") + text("num", px(0.5), Y0 + 20, "L/2") + text("num", X1, Y0 + 20, "L");
      return out + text("num", X0 + 6, 18, vi ? "bình phương của hàm sóng" : "square of the function", "start") + text("num", X1, H - 8, vi ? "vị trí trong hộp" : "place in the box", "end");
    },
  };
})());

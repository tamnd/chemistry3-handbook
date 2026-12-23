/* A2, chapter 7: two substances in one tube, one with 3 equal protons and one with 9. See figure.yaml. */
chbFigure("mix-two-substances", (function () {

  var W = 460, H = 280, AX = 150, L = 30, R = 430, BLUE = "#1D4ED8", RED = "#BE123C";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function at(shift) { return R - (R - L) * shift / 3; }
  function signal(shift, area, hex) {                                    // the height goes with the area, since both lines are equally wide
    var d = "", u, x, h = 112 * area / 108;
    for (u = -40; u <= 40; u++) { x = u / 130; d += (d ? "L" : "M") + at(shift + x).toFixed(1) + " " + (AX - h * 0.0006 / (x * x + 0.0006)).toFixed(1); }
    return '<path d="' + d + '" fill="none" stroke-width="2" ' + ink("stroke", hex) + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = 3 * v.first, b = 9 * v.second;
      return { one: a, two: b, share: 100 * v.first / (v.first + v.second),
        say: a === b ? "equal" : a > b ? "first" : v.first > v.second ? "trap" : "second" };
    },
    draw: function (v, m, t) {
      var out = [], k, vi = t.lang === "vi", rows = [[v.first, 3, m.one, BLUE, 196], [v.second, 9, m.two, RED, 240]];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', line("axis", L, AX, R, AX, ' stroke-width="1"'));
      for (k = 0; k <= 3; k++) out.push(line("axis", at(k), AX, at(k), AX - 5, ' stroke-width="1"'), text("num", at(k), AX + 16, String(k)));
      out.push(text("lab", L, 18, "ppm", "start"));
      out.push(signal(2.1, m.one, BLUE), signal(1.2, m.two, RED));
      out.push(text("lab", at(2.1), AX - 112 * m.one / 108 - 8, String(m.one)), text("lab", at(1.2), AX - 112 * m.two / 108 - 8, String(m.two)));
      rows.forEach(function (q) {
        out.push(text("lab", L, q[4] + 5, q[2] + " / " + q[1] + " = " + q[0], "start"));
        for (k = 0; k < q[0]; k++)
          out.push('<rect x="' + (130 + 25 * k) + '" y="' + (q[4] - 10) + '" width="20" height="20" rx="4" fill-opacity="0.3" fill="' + q[3] + '" stroke-width="1.2" ' + ink("stroke", q[3]) + "/>");
      });
      out.push(text("num", L, 272, vi ? "diện tích / số proton = số phân tử" : "area / protons = molecules", "start"));
      return out.join("");
    },
  };
})());

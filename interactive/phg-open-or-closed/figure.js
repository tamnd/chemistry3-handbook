/* F6, chapter 4: one closed glass on a balance, three moments, two opinions. See figure.yaml. */
chbFigure("phg-open-or-closed", (function () {
  var W = 460, H = 262, BLUE = "#1D4ED8", FIRE = "#D9480F", GREY = "#6B7280", GLASS = "#5B7F9E", ARM = 72, CX = 118, CY = 46;
  var MORE = [[0, 10, 10], [0, 0, 10]], SAY = [["start", "fire", "late"], ["start", "air", "rush"]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { more: MORE[v.who][v.step], say: SAY[v.who][v.step] }; },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", hex = v.who ? BLUE : FIRE;
      function words(p, q, text, more) { out.push('<text class="lab" x="' + t.f2(p) + '" y="' + t.f2(q) + '" ' + (more || "") + ">" + text + "</text>"); }
      function line(p, q, r, s, more) { out.push('<line class="line" x1="' + t.f2(p) + '" y1="' + t.f2(q) + '" x2="' + t.f2(r) + '" y2="' + t.f2(s) + '" ' + (more || "") + "/>"); }
      var a = 0.17 * m.more / 10, dx = ARM * Math.cos(a), dy = ARM * Math.sin(a), lx = CX - dx, ly = CY + dy, rx = CX + dx, ry = CY - dy;
      line(CX, CY, CX, 236, 'style="stroke-width:3"');
      line(CX - 32, 237, CX + 32, 237, 'style="stroke-width:4"');
      line(lx, ly, rx, ry, 'style="stroke-width:3"');
      out.push('<circle class="body" cx="' + CX + '" cy="' + CY + '" r="4"/>');
      // the glass with tin or calx in it
      var g = ly + 84, open = v.step === 2;
      line(lx, ly, lx, g - 52);
      if (open) { line(lx, g - 52, lx - 6, g - 40); line(lx, g - 52, lx + 6, g - 40); }
      out.push('<path fill="none" stroke-width="2" ' + ink("stroke", GLASS) + ' d="M' + t.f2(lx - 6) + " " + t.f2(g - (open ? 40 : 46)) + "V" + t.f2(g - 25) + "A26 26 0 1 0 " + t.f2(lx + 6) + " " + t.f2(g - 25) + "V" + t.f2(g - (open ? 44 : 46)) + (open ? "" : "L" + t.f2(lx) + " " + t.f2(g - 53) + "Z") + '"/>');
      out.push('<path fill="#9AA0AA" d="M' + t.f2(lx - 21) + " " + t.f2(g + 14) + "H" + t.f2(lx + 21) + "A26 26 0 0 1 " + t.f2(lx - 21) + " " + t.f2(g + 14) + 'Z"/>');
      if (v.step) out.push('<path fill="none" stroke="#D8D2C4" stroke-width="4" d="M' + t.f2(lx - 19) + " " + t.f2(g + 13) + "q6 -6 12 0t12 0t12 0" + '"/>');
      // the counterweight
      line(rx, ry, rx, ry + 52);
      out.push('<path fill="#C9A227" d="M' + t.f2(rx - 12) + " " + t.f2(ry + 54) + "h24l4 26h-32Z" + '"/>');
      // what passes: fire through the glass, or air through the open neck
      if (!v.who && v.step === 1) {
        [-1, 0, 1].forEach(function (k) { out.push('<path fill="none" stroke-width="2" ' + ink("stroke", FIRE) + ' d="M' + t.f2(lx + 14 * k) + " " + t.f2(g + 50) + "V" + t.f2(g + 22) + "m-4 6l4 -6l4 6" + '"/>'); });
        words(lx, g + 66, vi ? "lửa" : "fire", 'text-anchor="middle" ' + ink("fill", FIRE));
      }
      if (v.who && open) {
        out.push('<path fill="none" stroke-width="2" ' + ink("stroke", BLUE) + ' d="M' + t.f2(lx + 30) + " " + t.f2(g - 56) + "Q" + t.f2(lx) + " " + t.f2(g - 60) + " " + t.f2(lx) + " " + t.f2(g - 26) + "m-4 -7l4 7l4 -7" + '"/>');
        words(lx + 34, g - 52, vi ? "khí" : "air", ink("fill", BLUE));
      }
      // the record of the three moments
      words(232, 22, vi ? "Ý kiến:" : "The opinion:");
      words(232, 42, v.who ? (vi ? "thiếc lấy một phần không khí" : "the tin takes a part of the air") : (vi ? "lửa đi qua thuỷ tinh" : "fire goes through the glass"), 'font-weight="bold" ' + ink("fill", hex));
      (vi ? ["trước khi nung", "sau khi nung, vẫn kín", "đã mở"] : ["before the fire", "after the fire, still closed", "opened"]).forEach(function (name, k) {
        var y = 64 + 54 * k, on = k === v.step;
        out.push('<rect x="232" y="' + y + '" width="220" height="46" rx="4" fill="none" stroke-width="' + (on ? 2.2 : 0.8) + '" ' + ink("stroke", on ? hex : GREY) + "/>");
        words(242, y + 18, name, on ? 'font-weight="bold"' : "");
        words(242, y + 36, k > v.step ? "?" : MORE[v.who][k] ? (vi ? "nặng hơn 10 grain" : "10 grains heavier") : (vi ? "cân đứng yên" : "at rest"), ink("fill", k > v.step ? GREY : hex));
      });
      if (v.step) words(232, 246, vi ? "Ô giữa là ô quyết định." : "The middle box decides.");
      return out.join("");
    },
  };
})());

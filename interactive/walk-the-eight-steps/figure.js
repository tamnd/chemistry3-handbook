/* B2, chapter 7: one turn of the citric acid cycle, step by step, with the books of carbon and of electrons. The electrons that a molecule can still give to
   oxygen are counted from its formula: 4 c + h - 2 o - charge. */
chbFigure("walk-the-eight-steps", (function () {
  var W = 440, H = 300, CX = 150, CY = 150, R = 104, RED = "#BE123C", BLUE = "#1D4ED8", TEAL = "#0F6868";
  /* name, formula c h o z, new atoms at these places of the row, trays filled so far (round, square), CO2, GTP */
  var S = [
    ["oxaloacetate", 4, 2, 5, -2, [], 0, 0, 0, 0], ["citrate", 6, 5, 7, -3, [4, 5], 0, 0, 0, 0], ["isocitrate", 6, 5, 7, -3, [4, 5], 0, 0, 0, 0],
    ["2-oxoglutarate", 5, 4, 5, -2, [3, 4], 1, 0, 1, 0], ["succinyl−CoA", 4, 4, 4, -2, [2, 3], 2, 0, 2, 0], ["succinate", 4, 4, 4, -2, [2, 3], 2, 0, 2, 1],
    ["fumarate", 4, 2, 4, -2, [2, 3], 2, 1, 2, 1], ["malate", 4, 4, 5, -2, [2, 3], 2, 1, 2, 1], ["oxaloacetate", 4, 2, 5, -2, [2, 3], 3, 1, 2, 1]];
  function electrons(s) { return 4 * s[1] + s[2] - 2 * s[3] - s[4]; }
  function at(k, r) { var a = (112.5 - 45 * k) * Math.PI / 180; return [CX + r * Math.cos(a), CY - r * Math.sin(a)]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = S[v.step];
      return { carbon: s[1], gone: s[8], give: electrons(s), trays: 2 * (s[6] + s[7]), say: "s" + v.step };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = S[v.step], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, p, a, b, n, x, y, i;
      function text(c, x, y, w, anchor, ink) { out.push('<text class="' + c + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + (anchor || "middle") + '"' + (ink ? ' style="fill:' + ink + '"' : "") + ">" + w + "</text>"); }
      for (k = 1; k <= 8; k++) {
        a = at(k - 1 + 0.16, R); b = at(k - 0.2, R);
        out.push('<path fill="none" stroke="' + (k <= v.step ? TEAL : "#CDD2D8") + '" stroke-width="' + (k === v.step ? 5 : 2.4) + '" d="M' + t.f2(a[0]) + " " + t.f2(a[1]) + "A" + R + " " + R + " 0 0 1 " + t.f2(b[0]) + " " + t.f2(b[1]) + '"/>');
        p = at(k - 0.5, R + 17); text("num", p[0], p[1] + 4, String(k), "middle", k === v.step ? TEAL : "");
      }
      for (k = 0; k < 8; k++) {
        p = at(k, R); n = k === v.step % 8;
        out.push('<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="' + (n ? 11 : 6) + '" fill="' + (n ? TEAL : "#fff") + '" stroke="' + TEAL + '" stroke-width="1.8"/>');
      }
      text("lab", CX, CY - 22, s[0]);
      x = CX - 11 * (s[1] - 1);
      out.push('<path stroke="#1F2937" stroke-width="1.5" d="M' + t.f2(x) + " " + CY + "h" + 22 * (s[1] - 1) + '"/>');
      for (k = 0; k < s[1]; k++) out.push('<circle cx="' + t.f2(x + 22 * k) + '" cy="' + CY + '" r="8" fill="' + (s[5].indexOf(k) >= 0 ? RED : "#fff") + '" stroke="' + (s[5].indexOf(k) >= 0 ? RED : "#1F2937") + '" stroke-width="1.5"/>');
      text("num", CX, CY + 28, vi ? "đỏ: nguyên tử mới" : "red: the new atoms");
      text("lab", 290, 40, vi ? "đã ra" : "gone out", "start");
      for (i = 0; i < 2; i++) text("lab", 306 + 52 * i, 66, i < s[8] ? "CO₂" : "", "middle");
      text("lab", 290, 104, vi ? "khay đầy" : "full trays", "start");
      for (i = 0; i < 4; i++) {
        x = 304 + 34 * i; y = 128; n = i < 3 ? i < s[6] : s[7] === 1;
        out.push(i < 3 ? '<circle cx="' + x + '" cy="' + y + '" r="13" fill="' + (n ? "#DBEAFE" : "#fff") + '" stroke="' + BLUE + '" stroke-width="1.6"/>'
          : '<rect x="' + (x - 12) + '" y="' + (y - 12) + '" width="24" height="24" rx="3" fill="' + (n ? "#DBEAFE" : "#fff") + '" stroke="' + BLUE + '" stroke-width="1.6"/>');
        if (n) out.push('<circle cx="' + (x - 5) + '" cy="' + y + '" r="2.8" fill="' + BLUE + '"/><circle cx="' + (x + 5) + '" cy="' + y + '" r="2.8" fill="' + BLUE + '"/>');
      }
      text("num", 338, 156, "NADH"); text("num", 406, 156, "FADH₂");
      text("lab", 290, 194, "GTP", "start");
      out.push('<circle cx="340" cy="189" r="9" fill="' + (s[9] ? "#86198F" : "#fff") + '" stroke="#86198F" stroke-width="1.6"/>');
      return out.join("");
    },
  };
})());

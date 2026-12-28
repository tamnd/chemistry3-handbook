/* T6, chapter 13: light that enters a layer of liquid from the left, for one concentration, with the places where molecules react. See figure.yaml. */
chbFigure("fgt-depth-slide", (function () {
  var W = 440, H = 260, L = 84, R = 424, TOP = 40, FOOT = 190, WAIT = "#6D28D9", DONE = "#1F6B31";
  function left(mm, c) { return Math.pow(10, -c * mm / 10); }
  function px(mm) { return L + (R - L) * mm / 10; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = v.amount;
      return { half: 10 * Math.log10(2) / c, depth: 10 / c, share: 100 * (1 - left(10, c)), say: c < 1 ? "through" : c < 2.25 ? "deep" : c < 8.25 ? "skin" : "thin" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, x, y, mm, due = 0.5, spots = [], wide = (R - L) / 85, seen = 0, now;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + L + '" y="' + TOP + '" width="' + (R - L) + '" height="' + (FOOT - TOP) + '" fill="#9EA5B2"/>');
      for (i = 0; i < 85; i++) {
        out.push('<rect x="' + t.f2(L + wide * i) + '" y="' + TOP + '" width="' + wide + '" height="' + (FOOT - TOP) + '" shape-rendering="crispEdges" fill="#FFD664" fill-opacity="' + left((i + 0.5) * 10 / 85, v.amount).toFixed(3) + '"/>');
      }
      out.push('<rect x="' + L + '" y="' + TOP + '" width="' + (R - L) + '" height="' + (FOOT - TOP) + '" fill="none" stroke="#5F6B7A" stroke-width="1.5"/>');
      out.push('<rect x="12" y="' + (TOP + 6) + '" width="26" height="' + (FOOT - TOP - 12) + '" rx="6" fill="#FFE27A" stroke="#5F6B7A"/>');
      for (i = 0; i < 5; i++) {
        y = TOP + 19 + 28 * i;
        out.push('<path fill="none" stroke="#C98A00" stroke-width="2.2" d="M46 ' + y + "H76M70 " + (y - 4) + "L77 " + y + "L70 " + (y + 4) + '"/>');
      }
      for (i = 0; i < 90; i++) {
        spots.push([L + 7 + (R - L - 14) * ((0.12 + 0.7548776662466927 * (i + 1)) % 1), TOP + 8 + (FOOT - TOP - 16) * ((0.21 + 0.5698402909980532 * (i + 1)) % 1)]);
      }
      spots.sort(function (a, b) { return a[0] - b[0]; });
      /* Twelve packets enter. One molecule reacts each time that one more of them has been absorbed. */
      spots.forEach(function (p) {
        x = p[0]; y = p[1]; mm = 10 * (x - L) / (R - L); now = 12 * (1 - left(mm, v.amount));
        if (now >= seen + due) {
          seen += 1;
          out.push('<path fill="' + DONE + '" stroke="#ffffff" stroke-width="0.8" d="M' + t.f2(x) + " " + t.f2(y - 7) + "L" + t.f2(x + 7) + " " + t.f2(y) + "L" + t.f2(x) + " " + t.f2(y + 7) + "L" + t.f2(x - 7) + " " + t.f2(y) + 'Z"/>');
        } else out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="3.4" fill="' + WAIT + '" fill-opacity="0.75"/>');
      });
      if (m.depth <= 10) {
        x = px(m.depth);
        out.push('<line x1="' + t.f2(x) + '" y1="' + (TOP - 8) + '" x2="' + t.f2(x) + '" y2="' + FOOT + '" stroke="#B91C1C" stroke-width="2" stroke-dasharray="6 4"/>');
      }
      out.push('<text class="lab" x="' + R + '" y="16" text-anchor="end">' + (m.depth <= 10 ? (vi ? "vạch đứt: chín phần mười ánh sáng đã hết" : "dashed line: nine tenths of the light is gone") : (vi ? "ánh sáng ra tới phía sau" : "light comes out at the back")) + "</text>");
      [0, 2, 4, 6, 8, 10].forEach(function (d) { out.push('<text class="num" x="' + t.f2(px(d)) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + d + "</text>"); });
      out.push('<text class="lab" x="25" y="' + (FOOT + 16) + '" text-anchor="middle">' + (vi ? "đèn" : "lamp") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "độ sâu, mm" : "depth, mm") + "</text>");
      out.push('<text class="num" x="' + (L + R) / 2 + '" y="' + (FOOT + 56) + '" text-anchor="middle">' + (vi ? "hình thoi xanh: phân tử phản ứng" : "green diamond: a molecule that reacts") + "</text>");
      return out.join("");
    },
  };
})());

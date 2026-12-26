/* P6, chapter 5: one swing of carbon dioxide in one of its motions, and the heat that the motion takes at a temperature; see
   figure.yaml. The middle of the masses stays at rest. The swings are drawn far too wide. The colours are those of figs/P6/_p6.py. */
chbFigure("co2-shakes", (function () {
  var W = 420, H = 250, ENERGY = "#BE123C", GREY = "#6B7280", KELVIN = 1.438776877, STEPS = [667, 1333, 2349], M = 12.011 / 31.998;
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (more || "") + ">" + s + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var th = KELVIN * STEPS[v.motion - 1], x = th / v.T, a = Math.exp(-x), heat = x * x * a / Math.pow(1 - a, 2);
      return { theta: th, heat: heat, rest: 100 * (1 - a), say: heat < 0.1 ? "asleep" : heat < 0.9 ? "waking" : "awake" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = Math.sin(v.moment * Math.PI / 180), y = 84, x = W / 2, far = 88, out = [], p;
      var names = vi ? ["uốn cong", "kéo giãn chậm", "kéo giãn nhanh"] : ["the bend", "the slow stretch", "the fast stretch"];
      if (v.motion === 1) p = [[x - far, y - 30 * s * M], [x, y + 30 * s], [x + far, y - 30 * s * M]];
      if (v.motion === 2) p = [[x - far - 24 * s, y], [x, y], [x + far + 24 * s, y]];
      if (v.motion === 3) p = [[x - far - 32 * s * M, y], [x + 32 * s, y], [x + far - 32 * s * M, y]];
      function rod(a, b) {
        var dx = b[0] - a[0], dy = b[1] - a[1], n = Math.hypot(dx, dy), u = -4 * dy / n, w = 4 * dx / n;
        return [-1, 1].map(function (k) {
          return '<line class="stick" x1="' + t.f2(a[0] + k * u) + '" y1="' + t.f2(a[1] + k * w) + '" x2="' + t.f2(b[0] + k * u) + '" y2="' + t.f2(b[1] + k * w) + '"/>';
        }).join("");
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", x, 22, names[v.motion - 1]));
      [-1, 0, 1].forEach(function (k) { out.push('<line x1="' + (x + k * far) + '" y1="' + (y - 44) + '" x2="' + (x + k * far) + '" y2="' + (y + 44) + '" stroke="' + GREY + '" stroke-width="0.8" stroke-dasharray="3 3"/>'); });
      out.push(rod(p[0], p[1]) + rod(p[1], p[2]));
      [["O", "#C30503"], ["C", "#43474D"], ["O", "#C30503"]].forEach(function (a, i) {
        out.push('<circle class="atom" cx="' + t.f2(p[i][0]) + '" cy="' + t.f2(p[i][1]) + '" r="19" fill="' + a[1] + '"/>');
        out.push('<text class="symbol" x="' + t.f2(p[i][0]) + '" y="' + t.f2(p[i][1] + 6) + '" font-size="17" fill="#FFFFFF" text-anchor="middle">' + a[0] + "</text>");
      });
      var a0 = 70, wide = 280, top = 176;
      out.push(text("lab", a0, top - 10, vi ? "nhiệt dung của chuyển động này" : "heat capacity of this motion", "start"));
      out.push('<rect x="' + a0 + '" y="' + top + '" width="' + t.f2(wide * m.heat) + '" height="22" fill="' + ENERGY + '" fill-opacity="0.55"/>');
      out.push('<rect class="axis" x="' + a0 + '" y="' + top + '" width="' + wide + '" height="22" fill="none"/>');
      out.push(text("num", a0, top + 38, "0"));
      out.push(text("num", a0 + wide / 2, top + 38, vi ? "một nửa R" : "half of R"));
      out.push(text("num", a0 + wide, top + 38, "R"));
      return out.join("");
    }
  };
})());
